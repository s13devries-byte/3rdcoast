(() => {
'use strict';
const nav=document.getElementById('site-nav'), toggle=document.getElementById('nav-toggle');
if (toggle && nav) {
 const m=window.matchMedia('(max-width:800px)');
 const setOpen=open=>{nav.toggleAttribute('data-open',open);toggle.setAttribute('aria-expanded',String(open));toggle.firstChild.nodeValue=open?'Close ':'Menu '};
 const sync=()=>{toggle.hidden=!m.matches;setOpen(false)};
 sync(); document.documentElement.classList.add('js'); m.addEventListener('change',sync);
 toggle.addEventListener('click',()=>setOpen(toggle.getAttribute('aria-expanded')!=='true'));
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&m.matches&&nav.hasAttribute('data-open')){setOpen(false);toggle.focus()}});
 nav.addEventListener('click',e=>{if(e.target.closest('a'))setOpen(false)});
}
const expand=()=>{const el=document.getElementById(location.hash.slice(1));if(el&&el.tagName==='DETAILS')el.open=true};
expand();window.addEventListener('hashchange',expand);
const line=document.getElementById('contact-interest');
if(line){const names=new Map([['growth-strategy','Growth Strategy & Mapping'],['channel-development','Channel Development'],['direct-gtm','Direct GTM Development'],['partner-launch','Partner Launch & Growth'],['embedded-team','Embedded Growth Team'],['ai-enablement','Commercial Systems & AI']]);const chosen=names.get(new URLSearchParams(location.search).get('interest'));if(chosen){line.textContent='Your starting point: '+chosen+'.';line.hidden=false}}
})();
