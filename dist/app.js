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
const form=$('form')
if(form){
 const select=$('select')
 select.value=new URLSearchParams(location.search).get('service')||select.value
 if(select.selectedIndex<0)select.selectedIndex=0
 form.onsubmit=e=>{
 e.preventDefault()
 const body=[...new FormData(form)].map(([k,v])=>k+': '+(k==='Service'?select.selectedOptions[0].text:v)).join('\n')
 $('form p').textContent='Press Send in your email app. If it didn’t open, email TFLandscaping@yahoo.com or call (206) 498-5375.'
 location.href='mailto:TFLandscaping@yahoo.com?subject=Free%20estimate%20request&body='+encodeURIComponent(body)
 }
}
const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('reveal');observer.unobserve(e.target)}}))
document.querySelectorAll('section').forEach(s=>observer.observe(s))
