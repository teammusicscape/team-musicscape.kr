import sys,json,re,threading
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
sys.path.insert(0,'C:/Users/immir/AppData/Local/hermes/cache/scratch/web-audit-deps')
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]/'team_musicscape_web'
OUT=Path('C:/Users/immir/AppData/Local/hermes/cache/scratch/musicscape-english-audit');OUT.mkdir(exist_ok=True)
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}'
report=[]
with sync_playwright() as p:
 browser=p.chromium.launch(channel='msedge',headless=True)
 for width in [1440,390]:
  page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce');errors=[]
  page.on('pageerror',lambda e: errors.append(str(e)))
  page.route('**/*',lambda r:r.abort() if any(s in r.request.url for s in ['youtube','vercel/insights']) else r.continue_())
  for event in ['2025-sac','2025-incheon','2026-acc']:
   route=f'/projects/{event}/archive/'
   page.goto(base+route,wait_until='domcontentloaded');page.locator('button[data-lang=en]').click();page.wait_for_url('**/index-en.html');page.wait_for_timeout(250)
   assert page.locator('html').get_attribute('lang')=='en'
   if event in ['2025-sac','2025-incheon']:
    assert page.locator('.hero-slides img').evaluate_all('(imgs)=>imgs.some(i=>Number(getComputedStyle(i).opacity)>0.9)'), 'Reduced-motion hero is blank'
   leftovers=set()
   def collect():
    for text in page.locator('body').inner_text().splitlines():
     if re.search('[가-힣]',text) and not text.strip().startswith('@'):leftovers.add(text.strip())
   collect()
   if event=='2026-acc':
    for i in range(page.locator('#track-list button').count()):page.locator('#track-list button').nth(i).click();collect()
    for i in range(4):page.locator('#scene-next').click();collect()
    for i in range(page.locator('#filters button').count()):page.locator('#filters button').nth(i).click();collect()
   page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(OUT/f'{event}-{width}.png'),full_page=True)
   page.locator('button[data-lang=ko]').click();page.wait_for_url('**/index.html');assert page.locator('html').get_attribute('lang')=='ko'
   report.append({'event':event,'width':width,'roundtrip':True,'untranslated':sorted(leftovers),'errors':errors.copy()});errors.clear()
  page.goto(base+'/index-en.html');page.wait_for_timeout(400)
  page.locator('#projects').scroll_into_view_if_needed();page.wait_for_timeout(400);page.screenshot(path=str(OUT/f'homepage-{width}.png'))
  report.append({'page':'homepage','width':width,'overflow':page.evaluate('document.documentElement.scrollWidth>innerWidth'),'errors':errors.copy()})
  page.close()
 browser.close()
server.shutdown();(OUT/'archive-results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False,indent=2));assert all(not r.get('untranslated') and not r.get('errors') for r in report)
