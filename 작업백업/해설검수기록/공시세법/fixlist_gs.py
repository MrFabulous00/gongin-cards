import json,glob,html,re,os
R='/tmp/claude-0/s/364942225450/scratchpad/gs'; B='/home/user/공인중개사/부동산공시법및세법'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(B+'/해설데이터.json'))}; SU={'S'+str(s['unit']):s for s in json.load(open(B+'/단원요약.json'))}
F={'ask':'묻는 것','concept':'개념 잡기','keypoint':'제목 줄','tip':'함정·암기 팁','steps':'풀이','law_check':'법령 확인','source_issue':'부록 C'}
G={'overview':'첫 설명','keywords':'핵심 키워드','topics':'주제별 핵심','traps':'자주 나오는 함정'}
def where(x):
    p=x['field'].split('.')
    if x['id'][0]=='S': return G.get(p[0],p[0])
    if p[0]=='choices':
        l=D[x['id']]['choices'][int(p[1])]['label']; return '선택지 '+(l if len(l)<3 else '마지막 줄')
    return F.get(p[0],p[0])
def cur(x):
    o=D.get(x['id']) or SU[x['id']]
    for k in x['field'].split('.'): o=o[int(k)] if isinstance(o,list) else o[k]
    return o
e=html.escape; rows={'가':[], '나':[]}; n={}
for r in range(1,int(__import__('sys').argv[1])+1):
    for f in [f'{R}/r{r}/합침.json']:
        for x in json.load(open(f)):
            n[(r,x['kind'])]=n.get((r,x['kind']),0)+1
            if x['kind'] not in rows or x['field']=='law_status': continue
            i=x['id']; nm=f"{i[1:]}단원 단원요약" if i[0]=='S' else f"{int(i[:2])}회 {int(i[3:])}번"
            again='' if (x['new'] in cur(x)) else '<div class="g">이 문장은 뒤에 표현을 한 번 더 다듬었습니다.</div>'
            rows[x['kind']].append(((9 if i[0]=='S' else 0,i),f"<tr><td>{nm}<br><small>{where(x)}</small></td><td>{e(x['old'])}</td><td>{e(x['new']) or '(지움)'}{again}</td></tr>"))
print(n,{k:len(v) for k,v in rows.items()})
T={'가':'1. 그대로 외우면 시험에서 틀릴 수 있던 문장','나':'2. 답에는 영향이 없지만 사실이 틀렸거나, 옛 이름·옛 규정을 지금 것처럼 적은 문장'}
h='''<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><title>부동산공시법및세법 해설 고친 목록</title><style>@page{size:A4;margin:14mm 12mm}body{font:9.3pt/1.6 "Noto Sans KR","Noto Sans CJK KR",sans-serif;color:#1c2430}h1{font-size:17pt;color:#1f4e79;margin:0 0 2mm}h2{font-size:12pt;color:#1f4e79;margin:6mm 0 2mm;break-after:avoid}table{width:100%;border-collapse:collapse;table-layout:fixed}th{background:#e9eef6;text-align:left}td,th{border:1px solid #cfd8e3;padding:1.4mm 2mm;vertical-align:top;overflow-wrap:anywhere}tr{break-inside:avoid}thead{display:table-header-group}th:first-child{width:25mm}small,.g{color:#5b6878;font-size:8pt}</style><body><h1>부동산공시법및세법 기출문제집 해설 고친 목록</h1><p>2026년 12월 22일 검수. 정답과 보기별 O·X는 바뀌지 않았습니다. 뜻은 맞지만 조건을 보태거나 표현을 다듬은 문장은 이 목록에 넣지 않았습니다. 문장이 길면 바뀐 부분만 실었습니다.</p>'''
for k in rows:
    h+=f'<h2>{T[k]} ({len(rows[k])}건)</h2><table><thead><tr><th>위치</th><th>고치기 전</th><th>고친 뒤</th></tr></thead>'+''.join(x for _,x in sorted(rows[k],key=lambda t:t[0]))+'</table>'
open('/tmp/claude-0/s/364942225450/scratchpad/build/gs/fix.html','w').write(h)
