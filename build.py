from pathlib import Path
import json
out=Path('dist')
photos=json.load(open('photos.json'))
services=[
('maintenance','Landscape maintenance','Keep hedges shaped, beds weeded and walkways clear. We handle pruning, trimming, fresh bark and seasonal cleanups. Ask about pressure washing and gutter cleaning, too.','Tell us which areas need attention and whether you want a one-time cleanup or ongoing visits.'),
('pavers','Patios & pavers','Make room for a dining table, connect a gate to the back door or replace a worn driveway. Choose a paver shape, color and pattern that suit your home.','Share the approximate length and width, the current surface and how you plan to use the space.'),
('walls','Retaining walls','Turn a sloping edge into a level planting bed or terrace. We’ll look at the grade, access and materials with you before pricing the wall.','Include the approximate height and length and let us know if an old wall needs to come out.'),
('fencing','Wood fencing','Add privacy along a shared property line or enclose a backyard. We build wood fences to fit the terrain and the amount of screening you want.','Tell us the approximate fence length, preferred height and whether there’s an existing fence.'),
('planting','Planting & sod','Start a lawn with sod or seed, soften a fence line with shrubs or add shade with trees. We prepare the planting area and install your selections.','Describe the sunlight, current soil and how much time you want to spend on upkeep.')]
paths=['M4 5h5l2 5-3 2q2 4 6 5l2-3 5 2v4Q5 22 3 6Z','M3 12h18m-7-7 7 7-7 7','M12 22S4 14 4 9a8 8 0 1 1 16 0q0 5-8 13M15 9a3 3 0 1 1-6 0 3 3 0 1 1 6 0','M12 2l9 4v6q-1 7-9 10-8-3-9-10V6ZM8 12l3 3 5-6','M3 10l9-8 9 8v11H3zM9 21v-8h6v8','M12 3a9 9 0 1 1-9 9 9 9 0 0 1 9-9M12 7v6l4 2','M5 3h14v18H5zM9 8h6M9 12h6M9 16h3','M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z']
def icon(i):return f'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="{paths[i]}"/></svg>'
brand='<a class="brand" href="/"><img src="/mark.svg" alt=""><span>TWO FRIENDS<small>LANDSCAPING LLC</small></span></a>'
call=f'<a class="call" href="tel:+12064985375">{icon(0)} (206) 498-5375</a>'
cta=f'<a class="btn" href="/contact/">Free Estimate {icon(1)}</a>'
email='<a href="mailto:TFLandscaping@yahoo.com">TFLandscaping@yahoo.com</a>'
nav={'':'Home','services':'Services','recent-work':'Our Work','about':'About Us','reviews':'Reviews','contact':'Contact'}
trust='<aside>'+''.join(f'<b>{icon(i)}{t}</b>' for i,t in [(5,'25+ Years of Experience'),(3,'Licensed, Bonded & Insured'),(4,'Family Owned'),(6,'Free Estimates')])+'</aside>'
about=f'''<section class="split"><img loading="lazy" src="{photos[1]}" alt="A Two Friends Landscaping project"><div><label>MEET THE OWNER</label><h2>Salvador Silva</h2><p>Two Friends Landscaping LLC is a family business based in SeaTac. Since 2000, we’ve cared for residential and commercial properties, from the first spring cleanup to the last planting of fall.</p><p>Have a favorite shrub you want to keep? A slope that makes the backyard hard to use? Walk the property with us and show us what matters to you.</p>{call}</div></section>'''
faq='<section id="faq"><label>FAQ</label><h2>Common questions</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in [('How much does an estimate cost?','Consultations and estimates are free. Call or email to arrange a visit.'),('Do you maintain commercial properties?','Yes. We work with homeowners and commercial property managers. Include your preferred visit frequency when you reach out.'),('Do you work in my neighborhood?','We’re based in SeaTac, Washington. Send your city or ZIP code so we can confirm availability for your address.'),('Can I combine services?','Yes. List all the work you have in mind so we can discuss it during one walkthrough.')])+'</section>'
contact=f'''<section class="split tint estimate"><div><label>GET IN TOUCH</label><h2>Request a free estimate</h2><p>Tell Salvador about your property. Include photos in your email if you’d like us to see the space before a walkthrough.</p>{call}<p>{email}</p></div><form><label>Your name<input name="Name" autocomplete="name" required maxlength="70"></label><label>Phone number<input name="Phone" type="tel" autocomplete="tel" required pattern="[+() 0-9.\\-]{{7,22}}"></label><label>City or ZIP code<input name="Area" required maxlength="60"></label><label>Service<select name="Service"><option>Multiple services or unsure</option>{''.join(f'<option value="{s}">{t}</option>' for s,t,d,m in services)}</select></label><label>Project details (optional)<textarea name="Details" maxlength="500" placeholder="What would you like to change?"></textarea></label><button class="btn">Continue to email {icon(1)}</button><p role="status">Review and send the request in your email app.</p></form></section>'''
exec(Path('sections.py').read_text())
pages={'':hero+trust+cards+about+reviews+gallery(3)+faq+contact,'services':cards+faq,'recent-work':gallery(10),'about':about+trust+faq,'reviews':reviews+gallery(3),'contact':contact+faq,'privacy':'<section><h2>Privacy</h2><p>The estimate form prepares a draft in your email app. Your details reach Two Friends only when you send it. We use those details to discuss your project. Photos are served with this site. Google handles visits to the external review link. Contact us with privacy questions.</p></section>'}
for s,t,d,m in services:
 pages['services/'+s]=f'<section><label>RESIDENTIAL & COMMERCIAL</label><h2>{t}</h2><p>{d}</p><h3>For your estimate</h3><p>{m}</p>{cta.replace("/contact/","/contact/?service="+s)}</section>'+gallery(3)
 nav['services/'+s]=t
nav['privacy']='Privacy'
domain='https://www.twofriendslandscaping.com'
schema=json.dumps({'@context':'https://schema.org','@type':'HomeAndConstructionBusiness','name':'Two Friends Landscaping LLC','telephone':'+12064985375','email':'TFLandscaping@yahoo.com','foundingDate':'2000','url':domain})
for key,body in pages.items():
 title=('SeaTac Landscaping & Hardscaping' if not key else nav[key]+' | SeaTac, WA')+' | Two Friends Landscaping LLC'
 links=''.join(f'<a href="/{k+"/" if k else ""}" class="{"active" if key==k else ""}">{v}</a>' for k,v in list(nav.items())[:6])
 if key:body=body.replace('<h2>','<h1>',1).replace('</h2>','</h1>',1)
 folder=out/key
 folder.mkdir(exist_ok=True,parents=True)
 (folder/'index.html').write_text(f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{nav[key]} | Family-owned landscaping in SeaTac since 2000. Contact Salvador Silva for a free residential or commercial estimate."><meta property="og:title" content="{title}"><meta property="og:image" content="{domain}/hero.jpg"><link rel="icon" href="/mark.svg"><link rel="stylesheet" href="/style.css"><script type="application/ld+json">{schema}</script><script defer src="/app.js"></script><body><header>{brand}<nav>{links}</nav>{call}{cta}<button id="menu" aria-label="Menu" aria-expanded="false">☰</button></header><main>{body}</main><footer><strong>© 2026 Two Friends Landscaping LLC</strong>{call}{email}<a href="/#faq">FAQ</a><a href="/privacy/">Privacy</a>{cta}</footer></body></html>''')
(out/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{domain}/{k+"/" if k else ""}</loc></url>' for k in pages)+'</urlset>')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+domain+'/sitemap.xml')
