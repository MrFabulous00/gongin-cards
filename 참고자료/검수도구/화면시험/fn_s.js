const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const er=[];
const U='http://localhost:8765/index.html';
const init=()=>{const g=()=>JSON.parse(localStorage.getItem('__db')||'null');let cb=null;const snap=()=>({exists:!!g(),data:()=>g(),metadata:{fromCache:false,hasPendingWrites:false}});window.claude={use:async n=>n==='db'?{doc:p=>({onSnapshot:n=>{cb=n;setTimeout(()=>n(snap()),150)},set:async d=>{localStorage.setItem('__db',JSON.stringify(d))}})}:n==='user'?{id:async()=>'u'}:null}};
const mk=async()=>{const c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true});await c.addInitScript(init);const p=await c.newPage();p.on('pageerror',e=>er.push(e.message));await p.goto(U);await p.waitForSelector('.sj');await p.waitForTimeout(300);return[c,p]};
let [c,p]=await mk();console.log(1,await p.textContent('#gs'),'|',await p.textContent('#gt'),'|',await p.textContent('#gu'));
await p.evaluate(()=>document.querySelectorAll('.sj').forEach(d=>d.open=true));await p.click('[data-u=s1]');await p.waitForTimeout(200);await p.screenshot({path:'/tmp/claude-0/s/364942225450/scratchpad/ph/s_unit.png'});await p.click('[data-id=s1-06]');await p.waitForTimeout(400);
await p.evaluate(()=>{document.querySelectorAll('.sl')[5].scrollTop=333});
// 바로 닫기: 숨김 신호만 주고 0.05초 뒤 닫는다
await p.evaluate(()=>{Object.defineProperty(document,'visibilityState',{value:'hidden',configurable:true});document.dispatchEvent(new Event('visibilitychange'))});await p.waitForTimeout(50);
const d=await p.evaluate(()=>[localStorage.getItem('gg-card-v1'),localStorage.getItem('__db')]);await p.close();
p=await c.newPage();p.on('pageerror',e=>er.push(e.message));await p.goto(U);await p.waitForSelector('.sj');await p.waitForTimeout(300);await p.screenshot({path:'/tmp/claude-0/s/364942225450/scratchpad/ph/s_home2.png'});
console.log(2,'다시 열기',await p.textContent('#gs'),'|',await p.textContent('#gt'),'|',await p.textContent('#gu'));await p.click('#go');await p.waitForTimeout(300);console.log(await p.textContent('#ct'),'카드 안 위치',await p.evaluate(()=>document.querySelectorAll('.sl')[5].scrollTop),await p.textContent('#ms'));
await p.screenshot({path:'/tmp/claude-0/s/364942225450/scratchpad/ph/s_resume.png'});await p.click('#bk');await p.waitForTimeout(200);console.log('단원 화면',await p.textContent('#us'),'보던 곳 표시',await p.locator('.mk.h').count());
// 다른 기기(로컬 기록 없음, 계정 기록만)
let [c2,q]=await mk();await q.evaluate(x=>{localStorage.clear();localStorage.setItem('__db',x)},d[1]);await q.reload();await q.waitForSelector('.sj');await q.waitForTimeout(500);console.log(3,'다른 기기',await q.textContent('#gt'),await q.textContent('#sv'));
// 자주 나온 것 이어 보기
await q.evaluate(()=>document.querySelectorAll('.sj').forEach(d=>d.open=true));await q.click('[data-u=s1]');await q.click('#aB');await q.waitForTimeout(200);await q.click('#nx');await q.waitForTimeout(700);await q.click('#nx');await q.waitForTimeout(900);await q.reload();await q.waitForSelector('.sj');await q.waitForTimeout(300);console.log(4,await q.textContent('#gu'));await q.click('#go');await q.waitForTimeout(300);console.log(await q.textContent('#ct'));await q.click('#sr');await q.click('#bk');await q.click('#ub');await q.waitForTimeout(200);console.log(5,await q.textContent('#nA'));await q.click('#aA');await q.waitForTimeout(300);console.log(await q.textContent('#ct'));await q.click('#nx');await q.waitForTimeout(200);console.log('첫 화면으로',await q.isVisible('#home'));
// 옛 형식 기록
await q.evaluate(()=>{localStorage.clear();localStorage.setItem('gg-card-v1',JSON.stringify({last:{id:'s1-09',t:Date.now()-864e5},seen:{'s1-01':1},star:{},fs:20}))});await q.reload();await q.waitForSelector('.sj');await q.waitForTimeout(300);console.log(6,'옛 기록',await q.textContent('#gs'),await q.textContent('#gt'));
console.log('오류',er);await b.close()})()
