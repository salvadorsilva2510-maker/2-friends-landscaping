import {test} from 'node:test';
import assert from 'node:assert/strict';
import worker from './estimate-mailer.mjs';
const host='twofriendslandscaping.com';
const origin='https://'+host;
const payload={Name:'TEST - Website Estimate',Phone:'206 555 0100',Email:'test@example.com',Area:'SeaTac',Service:'maintenance',Details:'Test request only.',Website:'','cf-turnstile-response':'mock'};
const request=(data, requestOrigin=origin)=>new Request(origin+'/api/estimate',{method:'POST',headers:{Origin:requestOrigin,'Content-Type':'application/json'},body:JSON.stringify(data)});
test('valid submission sends exactly one formatted email to the fixed company inbox', async()=>{
 let mail;
 const original=globalThis.fetch;
 globalThis.fetch=async(url, options)=>{
  assert.match(url,/siteverify$/);
  assert.equal(JSON.parse(options.body).response,'mock');
  return Response.json({success:true,hostname:host,action:'estimate'});
 };
 try{
  const response=await worker.fetch(request(payload),{TURNSTILE_SECRET:'mock-secret',EMAIL:{send:async msg=>{mail=msg;return{messageId:'test'}}}});
  assert.equal(response.status,200);
  assert.deepEqual(await response.json(),{ok:true});
  assert.equal(mail.to,'TFLandscaping@yahoo.com');
  assert.equal(mail.replyTo,'test@example.com');
  assert.match(mail.text,/Landscape maintenance/);
 }finally{globalThis.fetch=original;}
});
test('rejects cross-origin and invalid data',async()=>{
 const env={TURNSTILE_SECRET:'mock-secret',EMAIL:{send:async()=>assert.fail('Should not send')}};
 assert.equal((await worker.fetch(request(payload,'https://other.example'),env)).status,403);
 assert.equal((await worker.fetch(request({...payload,Phone:'not a phone'}),env)).status,400);
 assert.equal((await worker.fetch(request({...payload,Website:'spam'}),env)).status,400);
 assert.equal((await worker.fetch(request({...payload,'cf-turnstile-response':''}),env)).status,400);
 assert.equal((await worker.fetch(request({...payload,Email:'test@example.com\r\nBcc:spam@example.com'}),env)).status,400);
});
test('rejects failed CAPTCHA and reports email failures, never a false success',async()=>{
 const original=globalThis.fetch;
 try {
  let sends=0;
  const env={TURNSTILE_SECRET:'mock-secret',EMAIL:{send:async()=>{sends++;throw Error('email rejected')}}};
  globalThis.fetch=async()=>Response.json({success:false});
  assert.equal((await worker.fetch(request(payload),env)).status,400);
  assert.equal(sends,0);
  globalThis.fetch=async()=>Response.json({success:true,hostname:host,action:'estimate'});
  assert.equal((await worker.fetch(request(payload),env)).status,502);
  assert.equal(sends,1);
 }finally{globalThis.fetch=original;}
});
test('missing bindings fails closed',async()=>{
 assert.equal((await worker.fetch(request(payload),{})).status,503);
});
