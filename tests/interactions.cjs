// Mocked interaction tests; actual browser visual checks are separate.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{join}=require('node:path');
const source=fs.readFileSync(join(__dirname,'../src/assets/site.js'),'utf8');
class E{constructor(tag='DIV'){this.tagName=tag;this.attrs=new Map;this.events={};this.firstChild={};this.classList={add(){}};this.hidden=true}
addEventListener(k,v){this.events[k]=v}getAttribute(k){return this.attrs.get(k)}setAttribute(k,v){this.attrs.set(k,v)}toggleAttribute(k,on){if(on)this.attrs.set(k,'');else this.attrs.delete(k)}hasAttribute(k){return this.attrs.has(k)}focus(){this.focused=true}}
function boot(width,search='',hash=''){
 const nav=new E,menu=new E,line=new E,detail=new E('DETAILS'),doc=new E,win=new E,media=new E;
 media.matches=width<=800;win.matchMedia=()=>media;doc.documentElement=new E;
 doc.getElementById=k=>({'site-nav':nav,'nav-toggle':menu,'contact-interest':line,'growth-strategy':detail}[k]);
 vm.runInNewContext(source,{document:doc,window:win,location:{search,hash},Map,URLSearchParams});
 return{nav,menu,line,detail,doc,media,win}
}
for(const w of [320,390,768,800,801,1024,1440]){
 const x=boot(w,'','#growth-strategy');assert.equal(x.menu.hidden,w>800);assert.equal(x.detail.open,true);assert.equal(x.menu.getAttribute('aria-expanded'),'false');
 if(w<=800){x.menu.events.click();assert.equal(x.nav.hasAttribute('data-open'),true);x.doc.events.keydown({key:'Escape'});assert.equal(x.menu.focused,true);assert.equal(x.nav.hasAttribute('data-open'),false);x.menu.events.click();x.media.matches=false;x.media.events.change();assert.equal(x.menu.hidden,true);assert.equal(x.nav.hasAttribute('data-open'),false)}
}
for(const key of ['growth-strategy','channel-development','direct-gtm','partner-launch','embedded-team','ai-enablement']){const x=boot(390,'?interest='+key);assert.equal(x.line.hidden,false);assert.match(x.line.textContent,/^Your starting point: /)}
for(const q of ['', '?interest=nope','?interest=__proto__','?interest=constructor','?interest=%3Cscript%3E'])assert.equal(boot(390,q).line.hidden,true);
console.log('PASS: seven viewport states, mobile menu/Escape, focus, resize reset, service anchor expansion, six allowed service interests, five invalid inputs.');

