// node 보기.js 코드 저장폴더 [카드번호,카드번호] : 카드를 390px 폭 전체 길이 그림으로 저장(풀이·자세한 설명 펼침). 넘친 곳이 있으면 알린다.
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [code,out,ns]=process.argv.slice(2),R=path.join(__dirname,'site');fs.mkdirSync(out,{recursive:true});
const sv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0].split('#')[0]));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('.html')?'text/html':'application/json'});r.end(d||'')})}).listen(0,async()=>{
const P=`http://localhost:${sv.address().port}/index.html#${code}-01`;const b=await chromium.launch(),er=[];
for(const w of [390,360]){const p=await b.newPage({viewport:{width:w,height:844},deviceScaleFactor:1});p.on('pageerror',e=>er.push(e.message));await p.goto(P);await p.waitForSelector('.sl');
await p.addStyleTag({content:'#view{position:static!important}#tr{display:block!important;overflow:visible!important}.sl{height:auto!important;overflow:visible!important}.hd1,.pg,.ft{display:none!important}html,body{height:auto!important}'});
await p.evaluate(()=>document.querySelectorAll('.sl details').forEach(d=>d.open=true));
const bad=await p.evaluate(()=>[...document.querySelectorAll('.sl')].flatMap((s,i)=>[...s.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().right>innerWidth+1&&e.getBoundingClientRect().width).slice(0,2).map(e=>`카드 ${i+1} 넘침 <${e.tagName}> ${(e.textContent||'').slice(0,30)}`)));
const tx=await p.evaluate(()=>{const o=[];document.querySelectorAll('.sl').forEach((s,i)=>s.querySelectorAll('figure svg').forEach(v=>{const vb=v.viewBox.baseVal,T=[...v.querySelectorAll('text')].map(t=>[t.textContent,t.getBBox(),t]);T.forEach(([a,x,t])=>{if(parseFloat(getComputedStyle(t).fontSize)*v.getBoundingClientRect().width/vb.width<12)o.push(`카드 ${i+1} 글자 작음: ${a}`);if(x.x<vb.x-1||x.x+x.width>vb.x+vb.width+1||x.y+x.height>vb.y+vb.height+2)o.push(`카드 ${i+1} 그림 밖: ${a}`)});for(let a=0;a<T.length;a++)for(let c=a+1;c<T.length;c++){const p=T[a][1],q=T[c][1],ox=Math.min(p.x+p.width,q.x+q.width)-Math.max(p.x,q.x),oy=Math.min(p.y+p.height,q.y+q.height)-Math.max(p.y,q.y);if(ox>2&&oy>4)o.push(`카드 ${i+1} 글자 겹침: ${T[a][0]} / ${T[c][0]}`)}}));return o});
console.log(w+'px',bad.length||tx.length?[...bad,...tx].join('\n'):'넘침·겹침 없음');
if(w===390){const s=p.locator('.sl'),n=await s.count(),L=ns?ns.split(',').map(Number):[...Array(n).keys()].map(i=>i+1);for(const i of L)await s.nth(i-1).screenshot({path:`${out}/${code}-${String(i).padStart(2,'0')}.png`})}
await p.close()}
console.log('오류',er);await b.close();sv.close()});
