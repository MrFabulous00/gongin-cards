const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const W='/tmp/claude-0/s/364942225450/scratchpad/build/';const F='file:///home/user/공인중개사/요약집/부동산학개론_요약집.html';
await Promise.all([['m',390],['d',1100]].map(async([n,w])=>{const c=await b.newContext({viewport:{width:w,height:900}});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.addInitScript(()=>{window.print=()=>{window.__pr=(window.__pr||0)+1}});await p.goto(F);await p.click('summary');
await p.click('[data-p="2"]');const g=()=>p.evaluate(()=>getComputedStyle(document.querySelector('.ks .bd')).backgroundColor);
const c1=await g();await p.click('#pr');const pr=await p.evaluate(()=>window.__pr);await p.reload();const c2=await g();
await p.click('summary');await p.click('[data-f="s"]');const s=await p.evaluate(()=>document.querySelectorAll('.cd:not(.hide)').length);
if(n=='d')await p.pdf({path:W+'filt.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
await p.click('[data-f="sabc"]');await p.click('[data-p="0"]');
const ov=await p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);
const dead=await p.evaluate(()=>[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.getAttribute('href').slice(1))).length);
const dup=await p.evaluate(()=>{const m={};document.querySelectorAll('[id]').forEach(e=>{if(!e.closest('defs'))m[e.id]=(m[e.id]||0)+1});return Object.keys(m).filter(k=>m[k]>1)});
console.log(n,{c1,c2,pr,s,ov,dead,dup,er});await p.evaluate(()=>window.scrollTo(0,0));await p.screenshot({path:W+'web_'+n+'.png'});
await p.click('summary');await p.evaluate(()=>document.querySelector('#u5c12').scrollIntoView());await p.screenshot({path:W+'web_'+n+'2.png'});}));
await b.close()})()
