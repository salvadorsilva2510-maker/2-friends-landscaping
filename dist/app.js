const $=s=>document.querySelector(s)
$('#menu').onclick=()=>$('#menu').setAttribute('aria-expanded',$('nav').classList.toggle('open'))
if($('.cover')){
const slides=[$('.cover').src,...Array.from(document.querySelectorAll('.grid img')).slice(0,2).map(i=>i.src)]
const names=['Outdoor living','Curved planting beds','Wood privacy fence']
let current=0
document.querySelectorAll('.controls button').forEach((b,i)=>b.onclick=()=>{
 current=(current+(i?1:2))%3
 const photo=$('.cover')
 photo.src=slides[current]
 photo.alt=names[current]
 if(!matchMedia('(prefers-reduced-motion: reduce)').matches)photo.animate([{opacity:0,transform:'scale(1.035)'},{opacity:1,transform:'scale(1)'}],{duration:650})
 $('.controls span').textContent='0'+(current+1)+' / 03'
 $('.controls strong').textContent=names[current]
})
}
const modal=$('dialog')
document.querySelectorAll('.grid button').forEach(b=>b.onclick=()=>{
 $('dialog img').src=b.firstChild.src; $('dialog img').alt=b.firstChild.alt
 modal.showModal()
})
if(modal)modal.onclick=()=>modal.close()
const form=$('#estimate-form')
if(form){
 const select=form.querySelector('select')
 const status=form.querySelector('[role="status"]')
 const submit=form.querySelector('button[type="submit"]')
 select.value=new URLSearchParams(location.search).get('service')||select.value
 if(select.selectedIndex<0)select.selectedIndex=0
 form.onsubmit=async e=>{
  e.preventDefault()
  if(submit.disabled)return
  const data=Object.fromEntries(new FormData(form))
  if(!data['cf-turnstile-response']){
   status.textContent='Please complete the security check. If it is unavailable, call (206) 498-5375 or email TFLandscaping@yahoo.com.'
   return
  }
  submit.disabled=true
  form.setAttribute('aria-busy','true')
  status.textContent='Sending your estimate request…'
  try{
   const response=await fetch('/api/estimate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
   const result=await response.json()
   if(!response.ok||!result.ok)throw new Error(result.error||'Your request could not be sent.')
   form.reset()
   status.textContent='Thank you! Your estimate request has been sent. We’ll be in touch soon.'
  }catch(error){
   status.textContent=(error.message||'We could not send your request.')+' You can also call (206) 498-5375 or email TFLandscaping@yahoo.com.'
  }finally{
   submit.disabled=false
   form.removeAttribute('aria-busy')
   if(window.turnstile)window.turnstile.reset()
  }
 }
}
const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('reveal');observer.unobserve(e.target)}}))
document.querySelectorAll('section').forEach(s=>observer.observe(s))
