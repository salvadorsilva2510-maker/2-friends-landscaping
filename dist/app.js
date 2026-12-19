const $=s=>document.querySelector(s)
const menu=$('#menu')
const nav=$('#site-navigation')
if(menu&&nav){
 const closeMenu=(restoreFocus=false)=>{
  nav.classList.remove('open')
  menu.setAttribute('aria-expanded','false')
  if(restoreFocus)menu.focus()
 }
 menu.addEventListener('click',()=>{
  const open=nav.classList.toggle('open')
  menu.setAttribute('aria-expanded',String(open))
 })
 nav.addEventListener('click',e=>{if(e.target.closest('a'))closeMenu()})
 document.addEventListener('click',e=>{if(!menu.contains(e.target)&&!nav.contains(e.target))closeMenu()})
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open'))closeMenu(true)})
 window.addEventListener('resize',()=>{if(window.innerWidth>1100)closeMenu()})
}
document.querySelectorAll('.work').forEach(work=>{
 const modal=work.querySelector('dialog')
 if(!modal)return
 const close=modal.querySelector('button')
 const photo=modal.querySelector('img')
 let trigger=null
 const finish=()=>{
  modal.classList.remove('legacy-open')
  document.documentElement.classList.remove('photo-open')
  if(trigger){trigger.focus();trigger=null}
 }
 const dismiss=()=>{
  if(typeof modal.close==='function'&&modal.open)modal.close()
  else modal.removeAttribute('open')
  finish()
 }
 work.querySelectorAll('.grid button').forEach(button=>button.addEventListener('click',()=>{
  const image=button.querySelector('img')
  if(!image)return
  trigger=button
  photo.src=image.currentSrc||image.src
  photo.alt=image.alt
  if(typeof modal.showModal==='function')modal.showModal()
  else{modal.setAttribute('open','');modal.classList.add('legacy-open')}
  document.documentElement.classList.add('photo-open')
  close.focus()
 }))
 close.addEventListener('click',dismiss)
 modal.addEventListener('click',e=>{if(e.target===modal)dismiss()})
 modal.addEventListener('close',finish)
 modal.addEventListener('keydown',e=>{if(e.key==='Escape'&&modal.classList.contains('legacy-open'))dismiss()})
})
document.querySelectorAll('.faq-list details').forEach(item=>item.addEventListener('toggle',()=>{
 if(item.open)item.parentElement.querySelectorAll('details[open]').forEach(other=>{if(other!==item)other.open=false})
}))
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
if('IntersectionObserver' in window){
const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('reveal');observer.unobserve(e.target)}}))
document.querySelectorAll('section').forEach(s=>observer.observe(s))
}
