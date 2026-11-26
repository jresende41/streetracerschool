from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import base64
root=Path(__file__).resolve().parents[1]/'public'
# Use local HTML bytes rather than a network request. No external navigation.
def content(f):
 s=BeautifulSoup(f.read_text(),'html.parser');
 for link in s.select('link[rel="stylesheet"]'):
  style=s.new_tag('style');style.string=(root/link['href'].lstrip('/')).read_text();link.replace_with(style)
 for script in s.select('script[src]'):
  if script['src'].startswith('/'):
   script.string=(root/script['src'].lstrip('/')).read_text();del script['src'];script.attrs.pop('defer',None)
   s.body.append(script.extract())
  else:script.decompose()
 for img in s.select('img[src]'):
  src=img['src']; p=root/src.lstrip('/')
  if src.startswith('/') and p.is_file():img['src']='data:image/svg+xml;base64,'+base64.b64encode(p.read_bytes()).decode()
 return str(s)
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);errors=[]
 for label,width,height in [('desktop',1440,1000),('mobile',390,844)]:
  for f in sorted(root.rglob('index.html')):
   page=browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1);page.on('pageerror',lambda e:errors.append(str(e)))
   page.set_content(content(f),wait_until='load');assert page.locator('h1').count()==1;assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(label,str(f))
   if f==root/'index.html':
    page.screenshot(path=f'/mnt/data/street-racer-home-{label}.png');assert page.locator('.event').count()==2;assert page.locator('.hero a').first.get_attribute('href')=='https://streetracer.centrix.app.br/'
    if label=='mobile':
     assert page.locator('.mobilebar').is_visible();page.click('.menu');assert page.locator('.navlinks').is_visible();page.keyboard.press('Escape');assert page.locator('.navlinks').is_hidden()
   if f==root/'agenda/index.html':
    if label=='desktop':page.screenshot(path='/mnt/data/street-racer-calendario.png')
    page.select_option('#kind','clinica');assert page.locator('.event:visible').count()==1;page.select_option('#kind','curso');assert page.locator('.event:visible').count()==1;page.select_option('#kind','');assert page.locator('.event:visible').count()==2
   if f==root/'contato/index.html':
    page.locator('#lead-form button[type=submit]').click();assert page.locator('input:invalid').count()>0;page.click('#privacy-settings');assert page.locator('#consent-banner').is_visible();page.click('#consent-reject');assert page.locator('#consent-banner').is_hidden()
   page.close()
 assert not errors,errors;browser.close();print('PASS: renderização local por HTML em 26 páginas desktop + 26 mobile; menu, filtros, validação e preferência; sem overflow ou erros JS capturados. Não equivale a teste HTTP real.')
