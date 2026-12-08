import sys, json, threading
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
sys.path.insert(0,'C:/Users/immir/AppData/Local/hermes/cache/scratch/web-audit-deps')
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]/'team_musicscape_web'
class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        path=self.path.split('?')[0]
        if '.' not in path.rsplit('/',1)[-1] and not path.endswith('/') and (ROOT/(path.lstrip('/')+'.html')).exists():
            self.path=path+'.html'
        super().do_GET()
    def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
results=[]
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    page=browser.new_page()
    page.route('**/*',lambda route:route.continue_() if route.request.url.startswith(base) else route.abort())
    for stem in ['index']+[f'work-{i}' for i in range(1,16)]:
        for extension in ['.html','']:
            page.set_viewport_size({'width':390 if not extension else 1440,'height':900})
            path='/' if stem=='index' and not extension else '/'+stem+extension
            page.goto(base+path)
            page.locator('[data-lang="en"]').click()
            page.wait_for_timeout(120)
            ok=page.locator('html').get_attribute('lang')=='en' and (stem+'-en') in page.url
            results.append({'path':path,'en':ok,'url':page.url})
            if ok:
                page.locator('[data-lang="ko"]').click();page.wait_for_timeout(120)
                results[-1]['ko']=page.locator('html').get_attribute('lang')=='ko' and (stem in page.url or stem=='index')
    browser.close()
server.shutdown()
print(json.dumps(results,indent=2));assert all(r['en'] and r.get('ko') for r in results),'language round-trip failed'
