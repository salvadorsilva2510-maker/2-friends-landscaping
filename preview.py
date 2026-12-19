import base64,json,re
from pathlib import Path
root=Path('dist')
def asset(name,mime):return 'data:image/'+mime+';base64,'+base64.b64encode((root/name).read_bytes()).decode()
pages={}
for p in root.rglob('index.html'):
 key='/'+str(p.relative_to(root))[:-10]
 pages[key]=p.read_text().split('<body>')[1].split('</body>')[0].replace('href="/','href="#/').replace('src="/hero.jpg"','src="'+asset('hero.jpg','jpeg')+'"').replace('/mark.svg',asset('mark.svg','svg+xml'))
images={url:asset(url[1:],'webp' if url.endswith('.webp') else 'avif') for url in json.load(open('photos.json'))}
js=(root/'app.js').read_text().replace("'/hero.jpg'","$('.cover')?.src").replace('location.search','route.search').replace("location.assign('/recent-work/')","location.hash='/recent-work/'")
html='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Two Friends Landscaping LLC</title><style>'+((root/'style.css').read_text()+(root/'services.css').read_text()).replace('/hero.jpg',asset('hero.jpg','jpeg'))+'</style><body><div id="site"></div><script>const pages='+json.dumps(pages)+''';
const images='''+json.dumps(images)+''';
function render(){
 const route=new URL(location.hash.slice(1)||'/','https://example.org')
 document.getElementById('site').innerHTML=(pages[route.pathname]||pages['/']).replace(/src="([/]photo[0-9]+[.]avif|[/]work[/][a-z0-9-]+[.]webp)"/g,(_,url)=>'src="'+images[url]+'"')
 window.scrollTo({top:0,behavior:'instant'})
 if(route.hash==='#faq')document.querySelector('#faq')?.scrollIntoView()
'''+js+'''
}
onhashchange=render
render()
</script></body></html>'''
Path('../outputs/TwoFriends.html').write_text(html)