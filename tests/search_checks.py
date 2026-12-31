"""Exercise real static builds in temporary outputs, never deploy or submit URLs."""
from html.parser import HTMLParser
from pathlib import Path
import hashlib,json,os,subprocess,sys,tempfile
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
BASE='https://3rdcoastsolutions.com'
P={'/','/services/','/approach/','/about/','/contact/','/services/partner-channel-development/','/services/outsourced-business-development/','/insights/referral-vs-integration/'}
EXCLUDED={'/work/','/work/case-study/read/'}
ALIAS='/work/case-study/'
EXPERIMENT='/austin-preview/'
class Doc(HTMLParser):
 def __init__(self,data):
  super().__init__();self.metadata={};self.rel={};self.graph=[];self.title='';self.current='';self.st=False;self.text=[];self.crumbs=[];self.in_crumbs=False;self.parse(data)
 def parse(self,data): self.feed(data);self.close()
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='meta':
   n=a.get('name') or a.get('property')
   if n:
    assert n not in self.metadata,n
    self.metadata[n]=a['content']
  if t=='link':self.rel[a.get('rel')]=a.get('href')
  if t=='script' and a.get('type')=='application/ld+json':self.st=True
  if t=='title':self.current=t
  if t=='nav' and a.get('aria-label')=='Breadcrumb':self.in_crumbs=True
 def handle_endtag(self,t):
  if t=='script':self.st=False
  if t=='title':self.current=''
  if t=='nav':self.in_crumbs=False
 def handle_data(self,t):
  if self.st:self.graph.extend(json.loads(t)['@graph'])
  elif self.current=='title':self.title+=t
  elif self.in_crumbs:self.crumbs.append(t)
  else:self.text.append(t)
def run(dest,*opts,okay=True,env=None):
 proc=subprocess.run([sys.executable,str(ROOT/'src/build.py'),'--output-dir',str(dest),*opts],capture_output=True,text=True,env=env)
 assert (proc.returncode==0)==okay,(opts,proc.stderr)
def inspect(d,prod):
 titles=[];desc=[]
 for path in sorted(P|EXCLUDED|{ALIAS}|({EXPERIMENT} if not prod else set())):
  raw=(d/path.strip('/')/'index.html').read_text();p=Doc(raw);titles.append(p.title);robots=p.metadata['robots']
  if path==ALIAS:
   assert '0;url=/work/' in raw and 'noindex' in robots;continue
  desc.append(p.metadata['description']);assert p.metadata['og:title']==p.title and p.metadata['og:description']==p.metadata['description']
  assert p.metadata['og:image:width']=='1200' and p.metadata['og:image:height']=='630' and p.metadata['twitter:card']=='summary_large_image'
  assert p.metadata['og:image'].startswith('https://');assert 'Organization' in [n['@type'] for n in p.graph]
  if prod:
   assert p.rel['canonical']==p.metadata['og:url']==BASE+path,(path,p.rel)
   assert ('noindex' in robots)==(path in EXCLUDED)
   if path!='/':
    trail=next(n for n in p.graph if n['@type']=='BreadcrumbList')['itemListElement']
    assert [item['name'] for item in trail]==p.crumbs, (path,trail,p.crumbs)
    assert trail[-1]['item']==BASE+path
   if path=='/contact/':
    assert '/#message_request' not in raw and 'https://intake.example.org/test' in raw
  else:
   assert 'noindex' in robots and 'noarchive' in robots and 'canonical' not in p.rel and 'og:url' not in p.metadata
 assert len(titles)==len(set(titles));assert len(desc)==len(set(desc))
 for page in (d/'services'/'index.html',d/'services'/'outsourced-business-development'/'index.html',d/'services'/'partner-channel-development'/'index.html',d/'insights'/'referral-vs-integration'/'index.html'):
  p=Doc(page.read_text());assert len(' '.join(p.text).split())>230, page
 reader=Doc((d/'work/case-study/read/index.html').read_text());assert len(' '.join(reader.text).split())>415
 assert (d/'_redirects').read_text().splitlines()==['/work/case-study/  /work/  301!']
 if prod:
  assert not (d/'austin-preview').exists() and not (d/'assets/austin-preview.css').exists()
  assert EXPERIMENT not in ''.join(p.read_text() for p in d.rglob('*.html'))
  tree=ET.parse(d/'sitemap.xml'); locs={e.text for e in tree.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')};assert locs=={BASE+p for p in P},locs
  assert BASE+'/sitemap.xml' in (d/'robots.txt').read_text(); h=(d/'_headers').read_text()
  assert '/assets/3rd-Coast-Case-Study-Preview.pdf\n  X-Robots-Tag: noindex' in h
 else: assert not (d/'sitemap.xml').exists() and 'X-Robots-Tag: noindex' in (d/'_headers').read_text()
with tempfile.TemporaryDirectory(prefix='3cs-seo-') as td:
 t=Path(td);preview=t/'preview';launch=t/'launch'
 opts=['--production','--canonical-origin',BASE,'--verified-domain','3rdcoastsolutions.com','--contact-url','https://intake.example.org/test','--verified-contact-url','https://intake.example.org/test']
 run(preview);inspect(preview,False)
 # Reuse a directory that previously contained the design preview.
 run(launch);inspect(launch,False)
 run(launch,*opts);inspect(launch,True)
 # Ineligible environments and old self-link cannot accidentally turn the preview into an indexed site.
 run(t/'bad1','--production',okay=False);run(t/'bad2','--canonical-origin',BASE,okay=False)
 run(t/'bad3',*opts,env=dict(os.environ,CONTEXT='deploy-preview'),okay=False)
 run(t/'bad4',*opts[:2],'https://unapproved.netlify.app',*opts[3:],okay=False)
 run(t/'bad5',*opts[:-4],'--contact-url',BASE+'/#message_request','--verified-contact-url',BASE+'/#message_request',okay=False)
 run(t/'bad6',*opts[:-1],'https://different.example.org',okay=False)
 run(ROOT/'dist',*opts,okay=False)
 run(launch);inspect(launch,False)
 assert not (launch/'sitemap.xml').exists()
 print('PASS: preview + launch + preview rollback; 10 content pages, alias, isolated/noindex visual preview, unique tags, visible/machine breadcrumbs, accessible reader, canonical and sitemap coverage, seven blocked unsafe configurations; no public deployment.')
