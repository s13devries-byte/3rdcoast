"""Build-time metadata and index controls; no network calls or runtime tracking."""
import argparse, json, os
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import Element, SubElement, tostring

BRAND = '3rd Coast Solutions'
PREVIEW = 'https://scintillating-dasik-b199e0.netlify.app'
LIVE_BRAND_HOSTS = {'3rdcoastsolutions.com', 'www.3rdcoastsolutions.com'}
OLD_CONTACT = 'https://3rdcoastsolutions.com/#message_request'
NOINDEX = 'noindex, nofollow, noarchive'
CASE_PAGES = {'/work/', '/work/case-study/read/', '/work/case-study/'}
ALIAS = '/work/case-study/'
TITLES = {
 '/': ('B2B Partnerships & Business Development', 'Build a B2B growth channel your team owns. 3rd Coast Solutions finds and tests partner opportunities, runs direct sales projects and supports channel handoff.'),
 '/services/': ('Outsourced Partnership & Business Development Services', 'Compare partner channel development, partner activation, direct sales tests and embedded growth teams. Start with one commercial question or a full engagement.'),
 '/approach/': ('How We Build B2B Partner Channels', 'See how 3rd Coast maps the customer journey, tests partner fit, advances live opportunities and hands your team the relationships and operating playbooks.'),
 '/about/': ('Meet Our Austin Partnerships Team', 'Meet the Austin team behind 3rd Coast Solutions. Our operators work alongside B2B teams on strategic partnerships, direct business development and channel ownership.'),
 '/contact/': ('Talk About Your B2B Growth Goals', 'Discuss a new partner channel, a customer segment or a signed partnership that needs to launch. Tell 3rd Coast what you sell and where growth is getting stuck.'),
 '/work/': ('Inside a Partner Channel Engagement', 'Explore the structure of a channel development engagement, from finding a commercial opening to handing over the operating plan. Public-safe editorial preview.'),
 '/work/case-study/read/': ('Read the Partner Channel Case Study Preview', 'Read the two-page branded editorial preview in your browser, switch to accessible text or download the PDF. Client details and results are not included.'),
}
BREAD = {'/':'Home','/services/':'Services','/approach/':'Approach','/about/':'About','/contact/':'Contact','/work/':'Case study','/work/case-study/read/':'Read online'}

def cli(root):
 p=argparse.ArgumentParser(description='Preview defaults to noindex. Production requires separate verification flags.')
 p.add_argument('--output-dir',type=Path,default=root/'dist')
 p.add_argument('--production',action='store_true')
 p.add_argument('--canonical-origin',default='')
 p.add_argument('--verified-domain',default='',help='Exact owner-verified corporate hostname; never a hosting alias')
 p.add_argument('--contact-url',default='')
 p.add_argument('--verified-contact-url',default='',help='Same HTTPS intake URL after checking the visitor flow')
 a=p.parse_args()
 if not a.production and any((a.canonical_origin,a.verified_domain,a.contact_url,a.verified_contact_url)):
  p.error('Launch options require --production. No mixed preview/production configuration.')
 if a.production:
  if a.output_dir.resolve()==(root/'dist').resolve(): p.error('Use a separate --output-dir for production; dist is always the preview.')
  origin=urlsplit(a.canonical_origin); contact=urlsplit(a.contact_url)
  if origin.scheme!='https' or origin.netloc not in LIVE_BRAND_HOSTS or origin.path not in ('','/') or origin.query or origin.fragment or origin.netloc!=a.verified_domain: p.error('Explicitly confirm a verified https:// 3rd Coast corporate origin and matching hostname.')
  if os.getenv('CONTEXT') in {'deploy-preview','branch-deploy','dev'}: p.error('Cannot index a preview deploy context.')
  if not (contact.scheme=='https' and contact.hostname and not contact.username and not contact.password and contact.hostname not in LIVE_BRAND_HOSTS and a.contact_url==a.verified_contact_url and not any(c.isspace() for c in a.contact_url)): p.error('Production requires a separately verified working HTTPS contact destination. Self-links and the legacy #message_request are not accepted.')
  a.canonical_origin='https://'+origin.netloc
 else: a.contact_url=OLD_CONTACT
 return a

def trail_for(path, title):
 trail=[('/',BREAD['/'])]
 if path.startswith('/work/') and path!='/work/':trail.append(('/work/',BREAD['/work/']))
 if path.startswith('/services/') and path!='/services/':trail.append(('/services/',BREAD['/services/']))
 if path!='/':trail.append((path,BREAD.get(path,title)))
 return trail

def crumbs(path,title):
 if path=='/': return ''
 items=''.join('<li><a href="'+escape(url,quote=True)+'">'+escape(label)+'</a></li>' if url!=path else '<li aria-current="page">'+escape(label)+'</li>' for url,label in trail_for(path,title))
 return '<nav aria-label="Breadcrumb" class="breadcrumb"><ol class="shell">'+items+'</ol></nav>'

def head(cfg,path,title,description):
 title,description=TITLES.get(path,(title,description))
 full=title+' | '+BRAND
 origin=cfg.canonical_origin
 index=cfg.production and path not in CASE_PAGES
 robots='index, follow, max-image-preview:large' if index else NOINDEX
 def meta(k,v,key='name'):
  return '<meta {}="{}" content="{}">'.format(key,escape(k,quote=True),escape(v,quote=True))
 tags=[meta('robots',robots),'<title>'+escape(full)+'</title>',meta('description',description)]
 tags += [meta(k,v,'property') for k,v in [('og:title',full),('og:description',description),('og:site_name',BRAND),('og:type','website'),('og:locale','en_US'),('og:image',(origin or PREVIEW)+'/assets/social-card.jpg'),('og:image:type','image/jpeg'),('og:image:width','1200'),('og:image:height','630'),('og:image:alt','3rd Coast Solutions: Build growth channels you can own')]]
 tags.append(meta('twitter:card','summary_large_image'))
 if cfg.production:
  tags.extend(['<link rel="canonical" href="'+escape(origin+path,quote=True)+'">',meta('og:url',origin+path,'property')])
 # On portable preview builds omit absolute entity IDs instead of claiming to be the production origin.
 org={'@type':'Organization','name':BRAND,'description':'Austin-based B2B partnerships and business development team.','address':{'@type':'PostalAddress','addressLocality':'Austin','addressRegion':'TX','addressCountry':'US'}}
 graph=[org]
 if origin:
  org.update({'@id':origin+'/#organization','url':origin+'/','logo':origin+'/assets/mark.svg'})
  graph.append({'@type':'WebSite','@id':origin+'/#website','url':origin+'/','name':BRAND,'publisher':{'@id':org['@id']}})
  if path!='/':
   trail=trail_for(path,title)
   graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':label,'item':origin+url} for i,(url,label) in enumerate(trail,1)]})
 tags.append('<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script>')
 return ''.join(tags)

def outputs(cfg,dist,paths):
 dirs='User-agent: *\nDisallow:\n'
 headers='/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n'
 if cfg.production:
  ns='http://www.sitemaps.org/schemas/sitemap/0.9'; root=Element('urlset',xmlns=ns)
  for path in dict.fromkeys(paths):
   if path not in CASE_PAGES:SubElement(SubElement(root,'url'),'loc').text=cfg.canonical_origin+path
  (dist/'sitemap.xml').write_bytes(tostring(root,encoding='utf-8',xml_declaration=True))
  dirs+='\nSitemap: '+cfg.canonical_origin+'/sitemap.xml\n'
  for route in ('/work/','/work/*','/assets/3rd-Coast-Case-Study-Preview.pdf','/assets/case-study-preview-*'):headers+=route+'\n  X-Robots-Tag: '+NOINDEX+'\n'
 else:
  headers+='  X-Robots-Tag: '+NOINDEX+'\n'
  (dist/'sitemap.xml').unlink(missing_ok=True)
 (dist/'robots.txt').write_text(dirs)
 (dist/'_headers').write_text(headers)
 (dist/'_redirects').write_text('/work/case-study/  /work/  301!\n')
 alias=dist/ALIAS.lstrip('/'); alias.mkdir(parents=True,exist_ok=True)
 (alias/'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0;url=/work/"><title>Case study has moved | 3rd Coast Solutions</title></head><body><main><h1>Case study has moved</h1><p><a href="/work/">Go to the case study</a></p></main></body></html>'.replace('noindex,follow',NOINDEX))
