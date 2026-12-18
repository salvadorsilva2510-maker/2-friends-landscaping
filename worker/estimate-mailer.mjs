// Cloudflare Worker; bind EMAIL to only the verified business inbox.
// Keep TURNSTILE_SECRET in Worker secrets, never in Git.
const recipient = 'TFLandscaping@yahoo.com';
const sender = 'estimates@forms.twofriendslandscaping.com';
const hosts = new Set(['twofriendslandscaping.com','www.twofriendslandscaping.com','2-friends-landscaping.pages.dev']);
const services = {
  'Multiple services or unsure':'Multiple services or unsure',
  maintenance:'Landscape maintenance',
  pavers:'Patios & pavers',
  walls:'Retaining walls',
  fencing:'Wood fencing',
  planting:'Planting & sod',
};
const respond = (status, body) => Response.json(body, {status,headers:{'Cache-Control':'no-store'}});
const fail = (status, error) => respond(status, {ok:false,error});
const clean = (value) => typeof value === 'string' ? value.trim() : '';
const phonePattern = /^[+() 0-9.\-]{7,22}$/;
const emailPattern = /^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/;
export default {
  async fetch(request, env) {
    if (request.method !== 'POST' || new URL(request.url).pathname !== '/api/estimate') return fail(405,'Please submit the estimate form.');
    const url = new URL(request.url);
    if (!hosts.has(url.hostname) || request.headers.get('Origin') !== url.origin) return fail(403,'Please submit from our website.');
    if (!request.headers.get('Content-Type')?.startsWith('application/json')) return fail(415,'Please use the estimate form.');
    if (!env.TURNSTILE_SECRET || !env.EMAIL) return fail(503,'The form is temporarily unavailable. Please call or email us.');
    let data;
    try {
      const reader = request.body?.getReader();
      if (!reader) return fail(400,'Please fill out the form.');
      let total = 0, raw = '';
      const decoder = new TextDecoder();
      while (true) {
        const part = await reader.read();
        if (part.done) break;
        total += part.value.byteLength;
        if (total > 8192) {
          await reader.cancel();
          return fail(413,'Your request is too long.');
        }
        raw += decoder.decode(part.value,{stream:true});
      }
      raw += decoder.decode();
      data = JSON.parse(raw);
    } catch { return fail(400,'Please fill out the form.'); }
    if (!data || typeof data !== 'object' || Array.isArray(data)) return fail(400,'Please fill out the form.');
    const name = clean(data.Name);
    const phone = clean(data.Phone);
    const email = clean(data.Email);
    const area = clean(data.Area);
    const service = clean(data.Service);
    const details = clean(data.Details);
    const token = clean(data['cf-turnstile-response']);
    const singleLine = x => !/[\r\n\x00-\x1f\x7f]/.test(x);
    if (clean(data.Website)) return fail(400,'Please submit the estimate form.');
    if (!name || name.length > 70 || !singleLine(name) || !phonePattern.test(phone) || !area || area.length > 60 || !singleLine(area) || !Object.hasOwn(services,service) || details.length > 500 || (email && (email.length > 150 || !singleLine(email) || !emailPattern.test(email)))) {
      return fail(400,'Check your name, phone number, city or ZIP, email and service details.');
    }
    if (!token || token.length > 2048) return fail(400,'Please complete the security check.');
    try {
      const verifyResponse = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
        method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify({secret:env.TURNSTILE_SECRET,response:token,remoteip:request.headers.get('CF-Connecting-IP')||undefined})
      });
      const result = await verifyResponse.json();
      if (!verifyResponse.ok || !result.success || result.hostname !== url.hostname || result.action !== 'estimate') return fail(400,'The security check expired. Please try again.');
    } catch { return fail(503,'The security check is unavailable. Please try again.'); }
    const text = [
      'New free estimate request from Two Friends Landscaping.',
      '', 'Name: '+name, 'Phone: '+phone, 'Email: '+(email||'Not provided'),
      'City or ZIP: '+area, 'Service: '+services[service], '',
      'Project details:', details||'Not provided'
    ].join('\n');
    try {
      await env.EMAIL.send({
        from:{email:sender,name:'Two Friends Landscaping Website'},
        to:recipient, subject:'New website estimate request', text,
        ...(email ? {replyTo:email} : {}),
      });
      return respond(200,{ok:true});
    } catch {
      return fail(502,'We could not send your request. Please try again or contact us directly.');
    }
  }
};
