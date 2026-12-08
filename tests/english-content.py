import sys,re
from pathlib import Path
sys.path.insert(0,'C:/Users/immir/AppData/Local/hermes/cache/scratch/web-audit-deps')
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parents[1]/'team_musicscape_web'
ko=BeautifulSoup((root/'index.html').read_text(encoding='utf-8-sig'),'html.parser')
en=BeautifulSoup((root/'index-en.html').read_text(encoding='utf-8-sig'),'html.parser')
assert len(en.select('.project-card'))==len(ko.select('.project-card')), 'English homepage missing project'
for event in ['2025-sac','2025-incheon','2026-acc']:
 f=root/'projects'/event/'archive/index-en.html'
 assert f.exists(),f'No English archive: {event}'
 s=BeautifulSoup(f.read_text(encoding='utf-8'),'html.parser')
 assert s.html.get('lang')=='en'
 for el in s(['script','style']):el.decompose()
 leftovers=[str(x).strip() for x in s.find_all(string=True) if x.__class__.__name__!='Comment' and re.search('[가-힣]',str(x)) and not str(x).strip().startswith('@')]
 assert not leftovers,(event,leftovers)
assert '2026.4.25.' not in en.get_text(),'Outdated Finland date'
print('English project parity and archive text coverage PASS')
