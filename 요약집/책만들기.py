"""과목 요약집 한 권: python3 책만들기.py <과목> <출력이름(확장자 없이)>
단원 파일(요약집/<과목>/N단원.py)을 모두 묶어 HTML과 PDF를 만든다. 쪽 번호는 두 번 돌려 채운다."""
import sys,os,re,glob,json,subprocess,tempfile,runpy,collections
import pymupdf
H=os.path.dirname(os.path.abspath(__file__)); S,OUT=sys.argv[1:3]
C=json.load(open(f'{H}/색상설정.json')); ST=[dict(x,min=(C.get('과목별기준',{}).get(S) or [y['min'] for y in C['단계']])[i]) for i,x in enumerate(C['단계'])]; tier=lambda n:next(s for s in ST if n>=s['min'])
D=json.load(open(f'{H}/../{S}/해설데이터.json')); tot=len(D); R=sorted({int(x['round']) for x in D})
US=sorted(int(re.search(r'(\d+)단원\.py$',f).group(1)) for f in glob.glob(f'{H}/{S}/*단원.py'))
tmp=tempfile.mkdtemp(); parts=[]; info=[]; cons=[]; head=''
for u in US:
    f=f'{tmp}/{u}.html'; r=subprocess.run([sys.executable,f'{H}/render_sum.py',S,str(u),f],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr)
    l=r.stdout.splitlines()[0]
    if '빠진 기출 []' not in l: print(f'주의 {u}단원:',l)
    h=open(f).read(); head=head or h
    m=re.search(r'<main class="wrap">(.*)</main>',h,re.S).group(1)
    m=re.sub(r'<h2 class="s">색이 뜻하는 것</h2>.*?(?=<h2 class="s">중요한 개념 순위)','',m,flags=re.S)
    m=re.sub(r'(id="|#)(c\d+)"',rf'\1u{u}\2"',m); m=re.sub(r'(id="|url\(#)(ar\w*)',rf'\1u{u}\2',m)
    parts.append(f'<div class="unit" id="u{u}">{m}</div>')
    M=runpy.run_path(f'{H}/{S}/{u}단원.py'); k=0; cc=collections.Counter()
    for t in M['TOPICS']:
        for c in t[3]:
            k+=1; n=len(set(c['refs'].split())); s=tier(n); cc[s['key']]+=1; cons.append((n,u,k,t[0],c['t'],s))
    info.append((u,M['NAME'],sum(x['topic'].split('-')[0]==str(u) for x in D),k,cc,len(M['OX']),[(t[0],t[1],1+sum(len(y[3]) for y in M['TOPICS'][:i])) for i,t in enumerate(M['TOPICS'])]))
hx=re.search(r'^(.*?)<main class="wrap">',head,re.S).group(1); js=re.search(r'</main>(.*)$',head,re.S).group(1)
hx=re.sub(r'<title>.*?</title>',f'<title>{S} 요약집</title>',hx)
hx=hx.replace('</style>','''
.unit{break-before:page}.unit .th.flow{break-before:auto}
.toc td{padding:1.3mm 2mm;border-bottom:1px solid #d9dee4;font-size:9.6pt;vertical-align:middle}.toc th{text-align:left;font-size:9pt;color:#4a535e;padding:1mm 2mm;border-bottom:2px solid #1f4e79}
.toc a,.tl a{color:inherit;text-decoration:none}.toc .nn{white-space:nowrap}.toc .bar{background:#1f4e79}.tl td{padding:.62mm 1.6mm;border-bottom:1px solid #d9dee4;font-size:8.7pt}.tl .nn{white-space:nowrap;width:1%}
.sub{display:block;font-size:8.4pt;color:#59636e;line-height:1.45}
.nav{display:flex;flex-wrap:wrap;gap:6px 14px}.nav a{color:#1f4e79}
@media screen{.unit{margin-top:36px}.unit,.tp{scroll-margin-top:60px}.toc td,.tl td{font-size:15px}.sub{font-size:13px}}
@media screen{.pg{display:none}}
@media screen and (max-width:640px){.toc td,.toc th{padding-left:1mm;padding-right:1mm}.toc td:nth-child(3),.toc th:nth-child(3){display:none}}
body:has([data-f="sabc"]:not(.on)) .pg{display:none}
'''+('@media print{.toc td{padding:.7mm 2mm}.sub{line-height:1.3;font-size:8.1pt}.toc th{white-space:nowrap}}' if len(US)>=12 else '')+'''
</style>''',1)
hx=hx.replace('<div class="row"><b>보기</b>','<div class="row nav"><b>단원</b>'+''.join(f'<a href="#u{i[0]}">{i[0]}. {i[1]}</a>' for i in info)+'</div><div class="row"><b>보기</b>',1)
lg=re.search(r'<div class="lg">.*?</div></div>',head,re.S).group(0)
mx=max(i[2] for i in info)
def front(pg):
    q=lambda a:pg.get(a,'')
    a=f'''<div class="uh"><div><div class="k">공인중개사 {"2차" if S in ("공인중개사법령및실무","부동산공법","부동산공시법및세법") else "1차"}</div><h1>{S} 요약집</h1></div><div class="n">제{R[0]}~{R[-1]}회 기출 {tot}문항 분석<br>개념 {len(cons)}개</div></div>
<p class="lead">기출문제집을 풀기 전에 개념을 잡고, 시험 직전에 색을 따라 훑는 책이다. 기출 문항은 들어 있지 않으며, 개념마다 어느 회차 몇 번에 나왔는지 적어 두었다.</p>
<h2 class="s">색이 뜻하는 것</h2>{lg}<p style="margin-top:2mm">개념마다 그 내용을 물은 기출 문항 수로 색을 정했다. 한 문항이 두 개념을 함께 물으면 양쪽에 세고, 다른 단원 문제에 섞여 나온 것도 센다. <mark>형광펜</mark>은 꼭 외울 말이다.</p>
<h2 class="s">차례</h2><table class="toc"><tr><th>단원</th><th>기출</th><th>개념</th><th>최빈출·빈출</th><th class="pg">쪽</th></tr>'''
    for u,n,c,k,cc,_,tp in info:
        sub=' · '.join(f'{x}' for _,x,_ in tp)
        a+=f'<tr><td><a href="#u{u}"><b>{u}. {n}</b><span class="sub">{sub}</span></a></td><td class="nn"><span class="bar" style="width:{16*c/mx:.1f}mm"></span>{c}</td><td class="nn">{k}개</td><td class="nn">{cc["s"]}개 · {cc["a"]}개</td><td class="nn pg">{q(f"u{u}")}</td></tr>'
    a+='</table>'
    top=sorted([c for c in cons if c[5]['key']=='s'],key=lambda c:(-c[0],c[1],c[2]))
    row=[f'<tr class="ks"><td style="background:var(--b)"><a href="#u{u}c{k}">{t}</a></td><td class="nn">{tid}</td><td class="nn">{n}문항</td><td class="nn pg">{q(f"u{u}c{k}")}쪽</td></tr>' for n,u,k,tid,t,s in top]
    h=(len(row)+1)//2
    a+=f'<h2 class="s last">시험 직전에 먼저 볼 최빈출 개념 {len(top)}개</h2><p style="margin-bottom:2mm">물은 문항이 많은 순서다. 시간이 없으면 이것부터 본다.</p><div class="rk">'+''.join('<table class="tl">'+''.join(x)+'</table>' for x in (row[:h],row[h:]))+'</div>'
    return a
def build(pg):
    open(OUT+'.html','w').write(hx+'<main class="wrap">'+front(pg)+''.join(parts)+'</main>'+js)
    subprocess.run(['node',f'{H}/../도구/topdf.js',OUT+'.html',tmp+'/o.pdf'],check=True)
    return pymupdf.open(tmp+'/o.pdf')
def pages(d):
    nm=d.resolve_names(); return {k:v['page']+1 for k,v in nm.items() if re.fullmatch(r'u\d+(c\d+)?',k)}
d=build({}); pg=pages(d); d=build(pg); assert pages(d)==pg,'쪽 번호가 바뀌었다'
miss=[i[0] for i in info if f'u{i[0]}' not in pg]; print('쪽 못 찾은 단원',miss)
toc=[]
for u,n,c,k,cc,_,tp in info:
    toc.append([1,f'{u}. {n}',pg[f'u{u}']])
    for tid,tn,first in tp: toc.append([2,f'{tid} {tn}',pg[f'u{u}c{first}']])
d.set_toc(toc); d.set_metadata({'title':f'{S} 요약집'}); d.save(OUT+'.pdf',garbage=4,deflate=True)
print('쪽수',len(d),'개념',len(cons),{s['이름']:sum(c[5]==s for c in cons) for s in ST})
