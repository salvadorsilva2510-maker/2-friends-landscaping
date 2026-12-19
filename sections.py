google='https://www.google.com/maps/place/Two+Friends+Landscaping+LLC/@47.513698,-121.8801586,8z/data=!4m8!3m7!1s0x54905b529b9413b1:0x63318842f03f3fbb!8m2!3d47.513698!4d-121.8801586!9m1!1b1!16s%2Fg%2F11n7y4k572'
captions=['Curved planting beds','Garden shaping','Commercial grounds care','Hedge trimming','Bark and gravel borders','Block retaining wall','Wood privacy fence','Raised gravel path',
 "Lakefront lawn",
 "Curved retaining wall and rock bed",
 "Cobblestone paver patio",
 "Retaining wall and steps",
 "Flagstone and gravel walkway",
 "Hillside block stairway",
 "Fire pit and patio",
 "Winding garden pathway",
 "Backyard patio",
 "Curved patio with block edging",
 "Front yard wood fence",
 "Stone and block retaining walls",
 "Paved walkway and garden edging",
 "Timber and stone garden steps",
 "Side yard paver walkway",
 "Wood deck and fence",
 "Lawn care and sculpted shrubs",
 "Stepping stones and river rock",
 "Interlocking side yard pavers",
 "Curved backyard walkway"]
stars='<span class="stars" aria-label="5 stars">★★★★★</span>'
rating=f'<a class="rating" href="{google}" target="_blank" rel="noopener"><b>5.0</b>{stars}<u>36 Google reviews</u> ↗</a>'
# Wide, geometric lettering for the main headline
letters={
'B':(78,'M0 0H46Q75 0 75 22Q75 35 62 40Q78 43 78 58Q78 80 48 80H0ZM22 17V32H43Q52 32 52 24Q52 17 43 17ZM22 48V63H46Q55 63 55 55Q55 48 46 48Z'),
'U':(82,'M0 0H23V45Q23 62 41 62Q59 62 59 45V0H82V46Q82 82 41 82T0 46Z'),
'I':(23,'M0 0H23V80H0Z'),
'L':(66,'M0 0H23V60H66V80H0Z'),
'T':(78,'M0 0H78V20H50V80H28V20H0Z'),
'F':(69,'M0 0H69V19H23V34H63V53H23V80H0Z'),
'O':(90,'M0 40A45 42 0 1 0 90 40A45 42 0 1 0 0 40M23 40A22 21 0 1 0 67 40A22 21 0 1 0 23 40'),
'R':(79,'M0 0H47Q77 0 77 27Q77 45 60 52L80 80H53L36 55H23V80H0ZM23 19V37H44Q54 37 54 28T44 19Z'),
'E':(70,'M0 0H69V18H23V31H64V48H23V62H70V80H0Z'),
'D':(84,'M0 0H38Q84 0 84 40T38 80H0ZM23 20V60H39Q61 60 61 40T39 20Z'),
'S':(77,'M73 10L63 27Q50 18 34 18Q24 18 24 23Q24 28 43 30Q77 34 77 55Q77 82 38 82Q15 82 0 70L11 53Q25 63 42 63Q54 63 54 57Q54 52 33 49Q1 45 1 24Q1-2 37-2Q58-2 73 10Z'),
' ':(19,''),'.':(21,'M0 59H21V80H0Z')}
letters.update({
'A':(84,'M0 80L30 0H54L84 80H60L54 63H29L23 80ZM35 45H48L42 25Z'),
'N':(84,'M0 0H23L61 44V0H84V80H61L23 36V80H0Z'),
'C':(82,'M80 13L66 30Q55 20 42 20Q22 20 22 40T42 60Q55 60 66 50L80 67Q65 82 42 82Q0 82 0 40T42-2Q65-2 80 13Z'),
'X':(82,'M0 0H27L41 23L55 0H82L55 40L82 80H55L41 57L27 80H0L27 40Z'),
'G':(88,'M85 13L71 30Q58 20 43 20Q22 20 22 40T43 60Q57 60 65 54V48H44V31H88V65Q69 82 43 82Q0 82 0 40T43-2Q68-2 85 13Z'),
'P':(77,'M0 0H45Q77 0 77 28T45 56H23V80H0ZM23 19V37H43Q54 37 54 28T43 19Z')
})
def lettering(line):
 x=0;paths=''
 for c in line:
  w,d=letters[c]
  if d:paths+=f'<path transform="translate({x} 0)" d="{d}"/>'
  x+=w+6
 return f'<svg aria-hidden="true" viewBox="0 -3 {x-6} 86" style="width:{(x-6)/8.45}%">{paths}</svg>'
hero=f'''<div class="hero"><img class="cover" fetchpriority="high" src="/hero.jpg" alt=""><div class="copy"><label>{icon(2)} KING COUNTY &amp; BEYOND <i></i> EST. 2000</label>
<h1 aria-label="Expert landscaping.">{lettering('EXPERT')}{lettering('LANDSCAPING.')}</h1>
<p>Professional landscaping and hardscaping for homes and businesses across King County and surrounding areas. Family owned, serving our community since 2000.</p>
<div class="actions">{cta}<a class="btn glass" href="/recent-work/">{icon(7)} View Our Work</a></div>
{rating}</div></div>'''
quotes=[
('Amy West','Backyard access','They graded the slopes and made safe, wide paths.'),
('James Avs','Front yard cleanup','Salvador and crew completely transformed the front of our new home.'),
('Eva','Retaining wall & drainage','Two Friends Landscaping did an outstanding job on our retaining wall and PVC gutter drainage system.'),
('Richard Marks','Project experience','The team at Two Friends Landscaping was professional, courteous, and incredibly efficient from start to finish.'),
('Drake P','Ongoing maintenance','Salvador and his team have provided exterior home maintenance and landscaping for our residence for almost two decades.'),
('Barrett Lavergne','Seasonal care','they’ve become our go-to crew for spring cleanups and landscaping needs.')]
reviews=f'''<section class="voices"><label>GOOGLE REVIEWS</label><h2>From our customers</h2>{rating}<div class="quotes">'''+''.join(f'<article><label>{topic.upper()}</label><blockquote>“{q}”</blockquote><b>{n}</b></article>' for n,topic,q in quotes)+f'''</div><a class="external" href="{google}" target="_blank" rel="noopener">Read reviews on Google ↗</a></section>'''
card_descriptions={'maintenance':'Trimming, weeding, and seasonal yard cleanups.','walls':'Strong, attractive walls that make sloped yards more usable.','fencing':'Wood fences for added privacy and a better-defined yard.','planting':'Fresh sod, shrubs, and trees to bring your yard to life.','pavers':'Custom patios, walkways, and driveways made for everyday use.'}
def gallery(n=None,indexes=None):
 ids=(list(indexes) if indexes is not None else [0,6,5,3,4,1,7,2]+list(range(8,len(photos))))[:n]
 return '<section class="work"><label>TWO FRIENDS LANDSCAPING</label><h2>Our completed projects</h2><div class="grid">'+''.join(f'<button type="button" aria-haspopup="dialog"><img loading="lazy" decoding="async" src="{photos[i]}" alt="{captions[i]}"><span>{captions[i]} ↗</span></button>' for i in ids)+'</div><dialog aria-label="Project photo"><button type="button" aria-label="Close photo">×</button><img alt="Enlarged project"></dialog>'+(f'<a class="row" href="/recent-work/">See all {len(photos)} photos →</a>' if n==3 else '')+'</section>'


# Dedicated Services pages: actual portfolio photography, distinct from the home preview.
service_visuals={
 'maintenance':(3,'Trimming, weeding, pruning and seasonal cleanups.',(24,1,2),'50% 50%'),
 'pavers':(17,'Custom patios, walkways and driveways made for everyday use.',(10,26,14),'50% 55%'),
 'walls':(9,'Turn slopes into usable space with thoughtfully built retaining walls.',(11,13,19),'50% 66%'),
 'fencing':(18,'Wood fencing for extra privacy, security and a well-defined yard.',(6,12,23),'50% 58%'),
 'planting':(8,'Fresh lawns, garden beds, shrubs and trees for a welcoming landscape.',(0,1,24),'50% 68%'),
}
cards='<section class="services"><label>RESIDENTIAL & COMMERCIAL</label><h2>What we do</h2><div class="tiles">'+''.join(f'<a href="/services/{s}/"><img loading="lazy" alt="" src="{photos[x]}"><small>0{i+1}</small><div class="tile-copy"><b>{t}{icon(1)}</b><p>{card_descriptions[s]}</p></div></a>' for i,((s,t,d,m),x) in enumerate(zip(services,[3,7,5,6,0])) if s!='pavers')+f'<a class="pave" href="/services/pavers/"><img loading="lazy" decoding="async" alt="" src="{photos[service_visuals["pavers"][0]]}" style="object-position:{service_visuals["pavers"][3]}"><small>02</small><div class="tile-copy"><b>Patios & pavers'+icon(1)+'</b><p>'+card_descriptions['pavers']+'</p></div></a></div></section>'
def service_hero(title,description,photo,actions,eyebrow='LANDSCAPING &amp; HARDSCAPING · KING COUNTY &amp; BEYOND',back=False):
 return f'''<section class="svc-hero"><div class="svc-hero-inner"><div class="svc-hero-copy">{'<a class="svc-back" href="/services/">← All services</a>' if back else ''}<span class="svc-kicker">{eyebrow}</span><h1>{title}</h1><p>{description}</p><div class="svc-actions">{actions}</div></div><div class="svc-hero-photo"><img src="{photos[photo]}" alt="{captions[photo]}" fetchpriority="high" decoding="async"></div></div></section>'''
def service_cards():
 parts=[]
 for slug,title,detail,estimate in services:
  photo,desc,examples,position=service_visuals[slug]
  parts.append(f'''<a class="svc-card" href="/services/{slug}/"><div class="svc-card-photo"><img src="{photos[photo]}" alt="" loading="eager" decoding="async" style="object-position:{position}"><h3>{title}</h3></div><div class="svc-card-body"><p>{desc}</p><span class="svc-card-link">Explore service <span class="svc-arrow">{icon(1)}</span></span></div></a>''')
 return '<section class="svc-collection"><div class="svc-collection-heading"><h2>Find the right service for your property.</h2><p>Residential and commercial landscaping, all from one local team.</p></div><div class="svc-grid">'+''.join(parts)+'</div></section>'
services_page=service_hero('Bring your <span>outdoors to life.</span>','From healthy lawns to patios, retaining walls and wood fences, we create and care for outdoor spaces across King County and surrounding areas.',24,cta+'<a class="btn svc-secondary" href="/recent-work/">View our work '+icon(1)+'</a>')+service_cards()
def service_detail(slug,title,description,estimate):
 photo,_,examples,_=service_visuals[slug]
 service_cta=cta.replace('/contact/','/contact/?service='+slug)
 return service_hero(title,description,photo,service_cta,eyebrow='KING COUNTY &amp; SURROUNDING AREAS',back=True)+gallery(3,indexes=examples)+f'''<section class="svc-estimate"><div class="svc-estimate-panel"><div><h2>Let's plan your project.</h2><p>{estimate}</p></div>{service_cta}</div></section>'''
