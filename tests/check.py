"""Offline regression: build from clean source, check routes, links, assets and privacy."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote, parse_qs
from collections import Counter
import shutil, tempfile, subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
PAGES={'index.html','austin-preview/index.html',*(s+'/index.html' for s in ('services','approach','work','about','contact','work/case-study','work/case-study/read','services/partner-channel-development','services/outsourced-business-development','insights/referral-vs-integration'))}
IDS={'growth-strategy','channel-development','direct-gtm','partner-launch','embedded-team','ai-enablement'}
class Tree(HTMLParser):
 def __init__(self):
  super().__init__();self.tags=[];self.refs=[];self.ids=set()
 def handle_starttag(self,t,attrs):
  a=dict(attrs);self.tags.append((t,a))
  if 'id' in a:
   assert a['id'] not in self.ids,('Duplicate ID',a['id']); self.ids.add(a['id'])
  for k in ('src','href'):
   if k in a:self.refs.append((t,a[k]))
def audit(d):
 files={str(f.relative_to(d)):f for f in d.rglob('*') if f.is_file()}
 assert {f for f in files if f.endswith('.html')}==PAGES
 trees={}
 for name in PAGES:
  path=files[name];t=Tree();t.feed(path.read_text());trees[name]=t;c=Counter(k for k,a in t.tags)
  assert c['h1']==c['main']==1 and c['form']==0,name
  assert path.read_text().split('</head>')[0].count('<title>')==1
  assert any(k=='meta' and a.get('name')=='robots' and 'noindex' in a.get('content','') for k,a in t.tags)
  if name=='work/case-study/index.html':
   assert any(k=='meta' and a.get('http-equiv')=='refresh' and a.get('content')=='0;url=/work/' for k,a in t.tags)
   continue
  assert any(k=='a' and a.get('href')=='#main-content' for k,a in t.tags)
  assert all('alt' in a and 'width' in a and 'height' in a for k,a in t.tags if k=='img')
  assert not any(a.get('src','').startswith(('http:','https:','//')) for k,a in t.tags)
  assert 'Website concept for review' in path.read_text()
  assert len([a for k,a in t.tags if k=='img' and a.get('class')=='brand-mark'])==2
  assert not any('wordmark' in ref or 'terrain.svg' in ref for k,ref in t.refs)
 assert IDS=={a['id'] for k,a in trees['services/index.html'].tags if k=='details'}
 count=0
 for name,t in trees.items():
  for tag,ref in t.refs:
   u=urlsplit(ref)
   if u.scheme:
    assert u.scheme=='https' and (u.netloc=='3rdcoastsolutions.com' or (name=='about/index.html' and ref in {'https://www.linkedin.com/in/andrew-barton-2b04a2123/','https://www.linkedin.com/in/rebein/','https://www.linkedin.com/in/seth-devries/','https://www.linkedin.com/in/grantljohnson/'})),ref
    continue
   p=(d/u.path.lstrip('/')) if u.path.startswith('/') else ((files[name].parent/u.path) if u.path else files[name])
   if p.is_dir():p=p/'index.html'
   assert p.is_file(),(name,ref)
   if u.fragment and str(p).endswith('.html'):assert unquote(u.fragment) in trees[str(p.relative_to(d))].ids,(name,ref)
   assert all(i in IDS for i in parse_qs(u.query).get('interest',[]))
   count+=1
 assert len([a for k,a in trees['about/index.html'].tags if k=='img' and a.get('src','').startswith('/assets/team-')])==4
 assert 'hypothetical commercial situations' not in files['work/index.html'].read_text()
 assert 'pending approval for publication' in files['work/index.html'].read_text()
 assert 'noindex' in files['_headers'].read_text()
 assert files['robots.txt'].read_text().strip()=='User-agent: *\nDisallow:'
 assert 'prefers-reduced-motion' in files['assets/site.css'].read_text()
 assert 'assets/signature.svg' in files and 'assets/austin-skyline.svg' not in files and 'assets/mark.svg' in files and 'assets/mark.png' not in files and 'assets/terrain.svg' not in files
 css=files['assets/site.css'].read_text()
 motif=files['assets/signature.svg'].read_text()
 assert 'glyph-lift' in css and 'prefers-reduced-motion:reduce' in css
 assert '.hero-glyph' in css and 'animation:none!important;transform:none!important' in css and 'mask-image:linear-gradient(to bottom' in css
 assert files['index.html'].read_text().count('class="hero-glyph"')==54 and 'hero-monograms' in files['index.html'].read_text()
 home=files['index.html'].read_text()
 variant=files['austin-preview/index.html'].read_text()
 assert 'austin-preview.css' not in home
 assert all('austin-preview.css' not in files[name].read_text() for name in PAGES-{'austin-preview/index.html'})
 assert variant.split('<body class="home-page austin-preview">')[1]==home.split('<body class="home-page">')[1]
 assert variant.count('class="hero-glyph"')==54
 assert '/assets/austin-preview.css' in variant and 'href="/austin-preview/"' not in home
 assert 'austin-waterfront.webp' in files['assets/austin-preview.css'].read_text()
 assert motif.count('<use href="#monogram"')==5 and 'width="168" height="182"' in motif
 assert 'Featured case study' in files['index.html'].read_text() and 'A listing is not an integration' in files['work/index.html'].read_text()
 assert 'client-owned commercial workflow' in files['index.html'].read_text()
 assert all('$' not in files[name].read_text() for name in PAGES)
 for name,f in files.items():
  assert not any(seg.startswith('.') or seg.startswith('__') for seg in f.relative_to(d).parts)
  if f.suffix in ('.html','.css','.js','.svg'):assert '/workspace/' not in f.read_text(),name
 assert not (d/'review').exists()
 preview=files['work/index.html'].read_text()
 assert 'pending approval for publication' in preview and 'not a statement of client performance' in preview and 'case-document-stage' in preview
 reader=files['work/case-study/read/index.html'].read_text()
 assert 'case-study-preview-1.webp' in reader and 'case-study-preview-2.webp' in reader and '3rd-Coast-Case-Study-Preview.pdf' in reader and 'download' in reader
 assert 'case-document-link' in preview and '/work/case-study/read/' in preview
 assert all(term not in files[name].read_text() for name in PAGES for term in ('360 Legal','Swyft Filings','Trademark Engine','SixFifty','Paychex','$2.16M','$1.9M','$769K'))
 return len(files),count
with tempfile.TemporaryDirectory(prefix='coast-build-test-') as path:
 t=Path(path);shutil.copytree(ROOT/'src',t/'src',ignore=shutil.ignore_patterns('__pycache__'))
 subprocess.run([sys.executable,str(t/'src/build.py')],check=True,stdout=subprocess.DEVNULL)
 first=audit(t/'dist')
 subprocess.run([sys.executable,str(t/'src/build.py')],check=True,stdout=subprocess.DEVNULL)
 assert first==audit(t/'dist')
 print(f'PASS: clean reproducible build: ten content pages + one legacy redirect + one isolated homepage preview; {first[0]} files and {first[1]} local links/assets; no collection, no hidden page, no external script, noindex and clear concept label.')
if (ROOT/'dist').exists(): print('Current dist:',audit(ROOT/'dist'))

