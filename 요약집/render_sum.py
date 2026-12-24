"""요약집 만들기: python3 render_sum.py <과목> <단원번호> <출력.html>
개념 색 = refs(그 개념을 물은 기출 수) → 색상설정.json 기준으로 자동."""
import sys,json,re,runpy,os,collections
H=os.path.dirname(os.path.abspath(__file__)); S,U,OUT=sys.argv[1:4]
M=runpy.run_path(f'{H}/{S}/{U}단원.py'); C=json.load(open(f'{H}/색상설정.json')); ST=[dict(x,min=(C.get('과목별기준',{}).get(S) or [y['min'] for y in C['단계']])[i]) for i,x in enumerate(C['단계'])]
D=json.load(open(f'{H}/../{S}/해설데이터.json')); T=json.load(open(f'{H}/../{S}/topics.json'))
CT=collections.defaultdict(lambda:collections.Counter()); ids={}
for x in D: CT[x['topic']][int(x['round'])]+=1; ids[(int(x['round']),int(x['q']))]=x['topic']
R=sorted({int(x['round']) for x in D}); ut=[t for t in T['units'] if t['id']==U][0]
tier=lambda n:next(s for s in ST if n>=s['min'])
OUTS={}; seen=set(); cards=[]; body=[]; k=0
for tid,tn,sub,cs in M['TOPICS']:
    n=sum(CT[tid].values()); rr=sorted(CT[tid]); out=sorted({tuple(map(int,a.split('-'))) for c in cs for a in c['refs'].split()}-{a for a,x in ids.items() if x.split('-')[0]==U}); OUTS[tid]=collections.Counter(a for a,_ in out); last=max(rr) if rr else 0; lo=max([a for a,_ in out] or [0])
    flow=' flow' if tid!=M['TOPICS'][0][0] else ''
    body.append(f'<section class="tp"><div class="th{flow}"><span class="c">{f"기출 {n}문항 · 13개 회차 중 {len(rr)}회 출제 · 최근 제{last}회" if n else "단독 문항은 없음"}{f'<br>다른 단원 문제에 섞여 {len(out)}문항 · 최근 제{lo}회' if out else ''}</span><h2>{tid} {tn}</h2><p>{sub}</p></div>')
    for c in cs:
        rf=sorted({tuple(map(int,a.split('-'))) for a in c['refs'].split()},reverse=True)
        for a in rf: assert a in ids,a
        seen|=set(rf); m=len(rf); s=tier(m); k+=1; cards.append((k,c['t'],m,s,tid))
        b=re.sub(r'(<table class="t.*?</table>|<svg.*?</svg>)',r'<div class="scr">\1</div>',c['body'],flags=re.S)
        refp=('<p class="refs">나온 곳(회차-번호): '+", ".join(f'<span style="white-space:nowrap">{a}-{b}'+("" if ids[(a,b)].split("-")[0]==U else "*")+"</span>" for a,b in rf)+"</p>") if rf else ""
        body.append(f'<article class="cd k{s["key"]}" data-k="{s["key"]}" id="c{k}"><div class="ch"><div class="r"><h3>{c["t"]}</h3><span class="cnt">기출 {m}문항</span><span class="bd">{s["별"]} {s["이름"]}</span></div><div class="one">{c["one"]}</div></div><div class="ct">{b}{refp}</div></article>')
    body.append('</section>')
alls={a for a,t in ids.items() if t.split('-')[0]==U}
print('개념',len(cards),'기출',len(alls),'빠진 기출',sorted(alls-seen),'다른 단원',sorted(seen-alls))
for c in cards: print(c[3]['이름'],c[2],c[1])
v=';'.join(f'--p{s["key"]}:{s["point"]};--b{s["key"]}:{s["bg"]}' for s in ST)+f';--hl:{C["형광펜"]}'
mx=max(c[2] for c in cards)
heat='<div class="scr"><table class="heat"><tr><th>주제</th>'+''.join(f'<th>{r}회</th>' for r in R)+'<th>합계</th></tr>'
for t in M['TOPICS']:
    heat+=f'<tr><td>{t[0]} {t[1]}</td>'+''.join(f'<td class="h{min(3,CT[t[0]][r])}">{CT[t[0]][r] or ("" if OUTS[t[0]][r] else "·")}{f"<i>+{OUTS[t[0]][r]}</i>" if OUTS[t[0]][r] else ""}</td>' for r in R)+f'<td><b>{sum(CT[t[0]].values())}</b></td></tr>'
heat+='</table></div>'
rg=[]
for i,s in enumerate(ST):
    rg.append(f'{s["min"]}문항 이상' if i==0 else (f'{s["min"]}~{ST[i-1]["min"]-1}문항' if s['min'] else f'{ST[i-1]["min"]-1}문항 이하'))
lg='<div class="lg">'+''.join(f'<div class="k{s["key"]}" style="background:var(--b);border-top:2px solid var(--p)"><span class="bd">{s["별"]} {s["이름"]}</span><br>{g}</div>' for s,g in zip(ST,rg))+'</div>'
rows=[f'<tr class="k{s["key"]}" ><td style="background:var(--b)"><a href="#c{k}">{t}</a></td><td>{tid}</td><td><span class="bar" style="width:{14*m/mx:.1f}mm;background:var(--p)"></span>{m}</td><td><span class="bd">{s["이름"]}</span></td></tr>' for k,t,m,s,tid in sorted(cards,key=lambda c:-c[2])]
h=(len(rows)+1)//2; rank='<div class="rk">'+''.join('<table class="rank">'+''.join(x)+'</table>' for x in (rows[:h],rows[h:]))+'</div>'
ox=M['OX']
q='<table class="ox">'+''.join(f'<tr><td>{i}</td><td>{a}</td><td class="bl">O · X</td></tr>' for i,(a,_,_,_) in enumerate(ox,1))+'</table>'
an='<table class="ox an">'+''.join(f'<tr><td>{i}</td><td class="{o}">{o}</td><td>{w} <span style="color:#59636e">(제{r.split("-")[0]}회 {r.split("-")[1]}번)</span></td></tr>' for i,(_,o,w,r) in enumerate(ox,1))+'</table>'
panel=f'''<details class="panel"><summary>색상 바꾸기 · 중요한 것만 보기</summary>
<div class="row"><b>보기</b><button data-f="sabc" class="on">전체</button><button data-f="sa">최빈출+빈출</button><button data-f="s">최빈출만</button></div>
<div class="row"><b>색 조합</b><button data-p="0">기본</button><button data-p="1">부드러운 색</button><button data-p="2">색약 배려</button><button data-p="3">흑백 인쇄</button></div>
<div class="row">'''+''.join(f'<span><b>{s["이름"]}</b> <label>글자 <input type="color" data-v="--p{s["key"]}"></label> <label>배경 <input type="color" data-v="--b{s["key"]}"></label></span>' for s in ST)+'''<label><b>형광펜</b> <input type="color" data-v="--hl"></label></div>
<div class="row"><button id="pr">이 색으로 인쇄·PDF 저장</button><span>바꾼 색은 이 기기에 저장됩니다.</span></div></details>'''
js='''const K=["s","a","b","c"],R=document.documentElement,PS=[%s,
[["#b4476b","#fdf0f4"],["#8a6d1f","#fbf6e4"],["#3f7a6b","#edf7f3"],["#66707c","#f6f7f8"],"#fff0b3"],
[["#a34700","#fde9d9"],["#0b5c93","#e2f0fa"],["#006b50","#e0f3ec"],["#5a5a5a","#f3f3f3"],"#fff2a0"],
[["#000000","#d9d9d9"],["#3a3a3a","#e9e9e9"],["#555555","#f5f5f5"],["#6b6b6b","#ffffff"],"#e2e2e2"]];
const I=[...document.querySelectorAll("input[data-v]")];let st={};
function put(k,v){R.style.setProperty(k,v);st[k]=v;I.forEach(i=>{if(i.dataset.v==k)i.value=v})}
function save(){try{localStorage.setItem("sumcolor",JSON.stringify(st))}catch(e){}}
function preset(n){PS[n].forEach((x,i)=>{if(i<4){put("--p"+K[i],x[0]);put("--b"+K[i],x[1])}else put("--hl",x)})}
preset(0);try{Object.entries(JSON.parse(localStorage.getItem("sumcolor")||"{}")).forEach(([k,v])=>put(k,v))}catch(e){}
I.forEach(i=>i.oninput=()=>{put(i.dataset.v,i.value);save()});
document.querySelectorAll("[data-p]").forEach(b=>b.onclick=()=>{preset(+b.dataset.p);save()});
document.querySelectorAll("[data-f]").forEach(b=>b.onclick=()=>{document.querySelectorAll("[data-f]").forEach(x=>x.classList.toggle("on",x==b));
document.querySelectorAll(".cd").forEach(c=>c.classList.toggle("hide",!b.dataset.f.includes(c.dataset.k)));
document.querySelectorAll(".tp").forEach(t=>t.classList.toggle("hide",!t.querySelector(".cd:not(.hide)")))});
document.getElementById("pr").onclick=()=>window.print();'''%json.dumps([[s['point'],s['bg']] for s in ST]+[C['형광펜']])
html=f'''<!DOCTYPE html><html lang="ko" style="{v}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{S} 요약집 {U}. {M["NAME"]}</title><style>{open(H+"/요약집.css").read()}</style></head><body>{panel}<main class="wrap">
<div class="uh"><div><div class="k">{S} 요약집 · {U}단원</div><h1>{M["NAME"]}</h1></div><div class="n">제{R[0]}~{R[-1]}회 기출 {len(alls)}문항<br>회차당 평균 {len(alls)/len(R):.1f}문항</div></div>
<p class="lead">{M["LEAD"]}</p><h2 class="s">색이 뜻하는 것</h2>{lg}<p style="margin-top:2mm">개념마다 그 내용을 물은 기출 문항 수로 색을 정했다. 한 문항이 두 개념을 함께 물으면 양쪽에 세고, 다른 단원 문제에 섞여 나온 것도 센다. <mark>형광펜</mark>은 꼭 외울 말이다.</p>
<h2 class="s">중요한 개념 순위</h2>{rank}<h2 class="s">언제 나왔나</h2>{heat}<p class="refs" style="margin-top:1mm">+ 숫자는 다른 단원 문제에 섞여 나온 수다. 개념별 ‘나온 곳’에는 *로 표시했다.</p><h2 class="s">공부 순서</h2><ol class="ord">{"".join(f"<li>{o}</li>" for o in M["ORDER"])}</ol>
{"".join(body)}<section class="oxs" style="margin-top:8mm"><h2 class="s">마무리 O·X {len(ox)}문장</h2><p>기출 지문을 다듬거나 옳게 고쳐 만든 문장이다. 답과 이유는 다음 쪽에 있다.</p>{q}<h2 class="s last">정답과 이유</h2>{an}</section></main><script>{js}</script></body></html>'''
open(OUT,'w').write(html)
