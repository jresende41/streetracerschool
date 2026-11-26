from pathlib import Path
from bs4 import BeautifulSoup
import json,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]/'public'; files=list(root.rglob('index.html')); links=0; titles=set(); dates=0
for f in files:
 s=BeautifulSoup(f.read_text(),'html.parser'); assert s.html['lang']=='pt-BR',f;assert len(s.select('h1'))==1,f; assert s.title and s.title.string not in titles,f;titles.add(s.title.string);assert s.select_one('meta[name="description"]')['content'];assert s.select_one('meta[name="robots"]')['content']=='noindex,nofollow';assert s.select_one('link[rel="canonical"]')['href'].startswith('https://www.streetracer.com.br/');assert len(s.select('main'))==1
 ids=[x['id'] for x in s.select('[id]')];assert len(ids)==len(set(ids)),f
 for el in s.select('a[href],link[href],script[src],img[src]'):
  h=el.get('href') or el.get('src');
  if h.startswith('/') and not h.startswith('//'):
   p=root/h.lstrip('/'); assert p.exists(),(f,h); links+=1
  if h.startswith('#'):assert s.find(id=h[1:]),(f,h)
 for el in s.select('script[type="application/ld+json"]'):json.loads(el.string)
 for el in s.select('img'):assert el.has_attr('alt')
 assert s.select_one('a[href="https://streetracer.centrix.app.br/"]'),f
 dates+=len(s.select('.event'))
assert 'Disallow: /' in (root/'robots.txt').read_text();tree=ET.parse(root/'sitemap.xml'); assert len(tree.getroot())==len(files)-2
print(f'PASS: {len(files)} páginas; {links} referências internas; {len(titles)} titles únicos; {dates} cards de eventos; sitemap e JSON-LD válidos; noindex preservado.')
