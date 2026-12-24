"""고정 템플릿으로 과목별 기출 정리 PDF용 HTML을 만든다.
사용: python3 render.py <과목폴더> <결과 JSON(병합본)> <출력 html>"""
import json,sys,html,os,collections
SUBJ_DIR,DATA,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
T=json.load(open(os.path.join(SUBJ_DIR,'topics.json')))
O=json.load(open(os.path.join(SUBJ_DIR,'official_answers.json')))
D=json.load(open(DATA))
SUMF=os.environ.get('SUMMARY')
SUM={u['unit']:u for u in json.load(open(SUMF))} if SUMF else {}
CSS=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'template.css')).read()
CIRC='①②③④⑤'
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def imgp(p): return p.replace('/home/user/공인중개사',ROOT)  # 저장소를 어디에 두어도 그림을 찾게 한다
def ans_txt(a):
    if a=='1,2,3,4,5': return '전항 정답'
    return ','.join(CIRC[int(x)-1] for x in a.split(','))
def esc(s): return html.escape(s or '')

import re
def short(l): return bool(re.fullmatch(r'[(]?(?:[①-⑤ㄱ-ㅎA-Za-z0-9→]|[가-하])[)]?',l))

TIERS=[(15,'s','★★★','최빈출'),(10,'a','★★','빈출'),(5,'b','★','보통'),(0,'c','','가끔')]
def tier(n):
    for th,c,st,nm in TIERS:
        if n>=th: return c,st,nm
def tbadge(items, last3):
    c,st,nm=tier(len(items))
    rs={d['round'] for d in items}
    hot='<span class="hot">최근 3회 연속</span>' if all(x in rs for x in last3) else ''
    return f'<span class="tier t{c}">{st+" " if st else ""}{nm}</span>{hot}'
NUMRE=re.compile(r'(§\s?\d+(?:조의?\d*)?|제\d+조(?:의\d+)?(?:\s?제\d+항)?|\d+분의\s?\d+|\d+/\d+|\d[\d,.]*\s?(?:년|개월|주|일|시간|억\s?\d*[천백]?\s?만?\s?원|억원|억|천만원|만원|원|㎡|%|배|개\s?층|층|세대|명|회|미만|이하|이상|초과))')
def hl(text, terms):
    s=esc(text)
    s=NUMRE.sub(lambda m:f'<b class="num">{m.group(0)}</b>', s)
    for t in terms:
        et=esc(t)
        i=s.find(et)
        if i<0: continue
        # 태그 안이면 건너뜀
        if s.rfind('<',0,i)>s.rfind('>',0,i): continue
        s=s[:i]+f'<mark>{et}</mark>'+s[i+len(et):]
    return s
def render_ans(d):
    law='';chg=''
    if d['law_check'].get('flag'):
        law=f'<div class="law">법령 확인 · {esc(d["law_check"].get("basis"))}: {esc(d["law_check"].get("note"))}</div>'
    if d.get('current_change'):
        chg=f'<div class="chg"><b>⚠ 현행법 기준 답 달라짐</b> — 위 정답은 큐넷 공식 정답(출제 당시 법 기준)이다. 시험에는 아래 현행 기준으로 외운다.<br>{esc(d["law_check"].get("note"))}<div class="src">근거: {esc(d["law_check"].get("basis"))}</div></div>'
        law=''
    if 'choices' not in d:
        return f'<div class="ans"><div class="h"><span class="qid">제{d["round"]}회 {d["q"]}번</span><span class="a">정답 {ans_txt(d["official_answer"])}</span><span class="k">{esc(d["keypoint"])}</span></div><div class="e">{esc(d["explanation"])}</div>{law}</div>'
    h=[f'<div class="ans2"><div class="h"><span class="qid">제{d["round"]}회 {d["q"]}번</span><span class="a">정답 {ans_txt(d["official_answer"])}</span><span class="k">{esc(d["keypoint"])}</span></div>'+chg]
    h.append(f'<div class="blk"><span class="lbl">묻는 것</span><span class="txt">{esc(d["ask"])}</span></div>')
    h.append(f'<div class="blk"><span class="lbl">개념 잡기</span><div class="txt" style="margin-top:.8mm">{esc(d["concept"])}</div></div>')
    if d.get('steps'):
        h.append('<div class="blk"><span class="lbl">풀이</span><ol class="steps">'+''.join(f'<li>{esc(x)}</li>' for x in d['steps'])+'</ol></div>')
    ansset=set(d['official_answer'].split(','))
    rows=[]
    for c in d['choices']:
        lab=c['label']; ox=c['ox'].upper()
        isans=lab in CIRC and str(CIRC.index(lab)+1) in ansset
        rows.append(f'<tr class="{"o" if ox=="O" else "x"}{" ans" if isans else ""}"><td class="no">{esc(lab) if short(lab) else "·"}</td><td class="ox">{"O" if ox=="O" else "X"}</td><td>{"" if short(lab) else "<b>"+esc(lab)+"</b> — "}{esc(c["why"])}</td></tr>')
    h.append('<div class="blk" style="margin-left:0"><span class="lbl" style="margin-left:4mm">선택지·보기 검토</span><table class="ch">'+''.join(rows)+'</table></div>')
    if d.get('tip'): h.append(f'<div class="tip"><b>함정·암기 팁</b> {esc(d["tip"])}</div>')
    h.append(law+'</div>')
    return ''.join(h)
by=collections.defaultdict(list)
for d in D: by[d['topic']].append(d)
for k in by: by[k].sort(key=lambda d:(-d['round'],d['q']))
subj=T['subject']; SEC='1차' if ('민법' in subj or '개론' in subj) else '2차'; rounds=sorted(int(r) for r in O['rounds'])
LAST3=rounds[-3:]
# 표시(개념 잡기 등)만 쪽 끝에 남지 않게 내용과 붙인다
KEEP='.blk>.lbl:has(+div),.blk>.lbl:has(+ol),.blk>.lbl:has(+table){display:block;width:fit-content;break-after:avoid;page-break-after:avoid}.ans2>.h{break-after:avoid;page-break-after:avoid}'
P=[f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{subj} 주제별 기출 정리</title><style>{CSS}{KEEP}</style></head><body>']
P.append(f'''<section class="cover"><div class="kicker">공인중개사 {SEC} · 주제별 기출 정리</div><h1 style="word-break:keep-all">{subj}</h1>
<div class="sub">제{rounds[0]}회~제{rounds[-1]}회 ({2014+rounds[0]-25}~{2014+rounds[-1]-25}년) · {len(D)}문항</div>
<table><tr><td>문제 원문</td><td>큐넷 공개 시험문제지에서 문항별로 잘라낸 원본 이미지 (A형 기준)</td></tr>
<tr><td>정답</td><td>큐넷 공개 최종정답 (두 판독자가 각각 읽어 전부 일치함을 확인)</td></tr>
<tr><td>해설</td><td>원본 문제 이미지를 보고 새로 쓴 쉬운 해설 (묻는 것 → 개념 잡기 → 풀이 → 선택지 검토 → 함정·팁). 다른 검토자가 원본을 다시 보며 O·X, 계산, 법령을 하나씩 검산·교정</td></tr>
<tr><td>단원 요약</td><td>단원마다 핵심 키워드, 주제별 핵심, 자주 나오는 함정을 첫머리에 정리 (작성 후 별도 검토)</td></tr>
<tr><td>작성일</td><td>2026년 12월</td></tr></table></section>''')
NOTES='''<section class="notes"><h2>일러두기</h2><ul>
<li><b>단원 첫 쪽의 요약을 먼저 읽으세요.</b> 핵심 키워드와 주제별로 시험에 나오는 결론을 모았습니다. 주제 옆 숫자는 제25~37회 출제 문항 수입니다.</li>
<li><b>먼저 풀고, 나중에 확인하세요.</b> 주제마다 문제를 모두 싣고, 그 주제의 끝에 「정답과 해설」을 모았습니다.</li>
<li>문항 머리의 <b>제○회 ○번</b>은 해당 회차 1차 시험지(A형)의 문항 번호입니다. 같은 문항은 한 번만 실었습니다.</li>
<li>정답은 <b>시험 당시 공식 최종정답</b>입니다. <span class="badge multi">복수정답</span> <span class="badge multi">전항 정답</span>은 공식 발표에 따른 처리입니다.</li>
<li><span class="badge law">법령 확인</span> 표시는 정답이 법령·제도의 구체적 내용(세율, 기준 금액·면적, 기간, 제도 시행·폐지 등)에 기대는 문항입니다. 이 표시가 붙은 문항은 2026년 12월 기준 현행 법령을 웹으로 다시 확인해 해설에 반영했습니다. 시험 직전에 법이 또 바뀔 수 있으니 <b>최신 법령이나 기본서로 한 번 더 확인</b>하세요.</li>
<li><span class="badge chgb">현행 답 달라짐</span> 표시는 출제 뒤 법령·판례가 바뀌어 지금 기준으로는 답이 달라지는 문항입니다. 정답 칸은 큐넷 공식 정답(출제 당시 기준)이고, 해설 맨 위 빨간 상자에 <b>지금 외워야 할 현행 기준</b>을 적었습니다.</li>
<li>주제 중요도는 13개 회차 출제 문항 수로 표시했습니다. <span class="tier ts">★★★ 최빈출</span> 15문항 이상, <span class="tier ta">★★ 빈출</span> 10~14문항, <span class="tier tb">★ 보통</span> 5~9문항, <span class="tier tc">가끔</span> 4문항 이하입니다. <span class="hot">최근 3회 연속</span>은 최근 3개 회차에 모두 나온 주제입니다. 요약의 <mark>형광펜</mark>은 핵심 키워드, <b class="num">파란 굵은 글씨</b>는 숫자·기간·조문입니다. 시간이 없으면 빨강·주황 주제부터 보세요.</li>
<li>해설의 <b>선택지·보기 검토</b> 표에서 O·X는 <b>그 지문 내용이 옳은지</b>를 뜻합니다(정답 여부가 아님). 정답 줄은 색으로 표시했습니다. 「틀린 것은?」 문제의 정답은 X 줄입니다.</li>
<li>부록에 회차별 정답표, 법령 확인 목록, 기존 정리본에서 고친 내용을 실었습니다.</li></ul></section>'''
if SEC=='2차':
    NOTES=NOTES.replace('해당 회차 1차 시험지','해당 회차 2차 시험지').replace('기존 정리본에서 고친 내용','출제·채점 참고 사항')
    NOTES=NOTES.replace('표시는 정답이 법령·제도의 구체적 내용(세율, 기준 금액·면적, 기간, 제도 시행·폐지 등)에 기대는 문항입니다.','표시는 출제 뒤에 관련 법령이 바뀌었거나, 기준 금액·기간처럼 현행 확인이 필요한 문항입니다.')
if not SUM:  # 요약은 따로 만든 요약집에 있다
    i=NOTES.index('<li><b>단원 첫 쪽의 요약을'); j=NOTES.index('</li>',i)+5
    NOTES=NOTES[:i]+'<li>이 책은 <b>기출문제와 해설</b>만 담았습니다. 개념 정리는 따로 만든 <b>요약집</b>을 보세요.</li>'+NOTES[j:]
    i=NOTES.index(' 요약의 <mark>'); j=NOTES.index('조문입니다.',i)+len('조문입니다.')
    NOTES=NOTES[:i]+NOTES[j:]
    P[-1]=re.sub(r'<tr><td>단원 요약</td>.*?</tr>\n','',P[-1])
P.append(NOTES)
# TOC
P.append('<section class="toc"><h2>목차</h2>')
for u in T['units']:
    n=sum(len(by[t[0]]) for t in u['topics'])
    P.append(f'<div class="unit"><a href="#u{u["id"]}">{u["id"]}. {esc(u["name"])}</a> <span style="color:#5b6470;font-weight:400">({n}문항)</span></div>')
    for tid,tn in u['topics']:
        if not by[tid]: continue
        P.append(f'<div class="topic"><a href="#t{tid}">{tid} {esc(tn)}</a><span>{tbadge(by[tid],LAST3)} {len(by[tid])}문항</span></div>')
P.append('<div class="unit"><a href="#appx">부록</a></div></section>')
for u in T['units']:
    P.append(f'<h2 class="unit-title" id="u{u["id"]}">{u["id"]}. {esc(u["name"])}</h2>')
    S=SUM.get(u['id'])
    if S:
        tn=dict((a,b) for a,b in u['topics'])
        n=sum(len(by[t[0]]) for t in u['topics'])
        P.append(f'<section class="usum"><div class="usum-h">단원 요약 · {esc(u["name"])} <span>기출 {n}문항 (제{rounds[0]}~{rounds[-1]}회)</span></div>')
        P.append('<div class="legend">중요도(13개 회차 출제 문항 수): <span class="tier ts">★★★ 최빈출</span> 15문항 이상 <span class="tier ta">★★ 빈출</span> 10~14 <span class="tier tb">★ 보통</span> 5~9 <span class="tier tc">가끔</span> 4 이하 · <span class="hot">최근 3회 연속</span> 제{0}~{1}회 모두 출제 · <mark>형광펜</mark> 핵심 키워드 · <b class="num">파란 굵은 글씨</b> 숫자·기간·조문</div>'.format(LAST3[0],LAST3[-1]))
        P.append(f'<p class="ov">{esc(S["overview"])}</p><div class="kw-t">핵심 키워드</div><dl class="kw">'+''.join(f'<dt>{esc(k["term"])}</dt><dd>{esc(k["meaning"])}</dd>' for k in S['keywords'])+'</dl>')
        P.append('<div class="kw-t">주제별 핵심</div>')
        for t in S['topics']:
            its=by.get(t['id'],[])
            if not its: continue
            rs=sorted({d['round'] for d in its})
            terms=sorted({k['term'] for k in S['keywords'] if len(k['term'])>=2},key=len,reverse=True)
            tc=tier(len(its))[0]
            P.append(f'<div class="tp tp{tc}"><div class="tp-h">{tbadge(its,LAST3)} {t["id"]} {esc(tn.get(t["id"],""))}<span>{len(its)}문항 · 출제 {len(rs)}개 회차 · 최근 제{rs[-1]}회</span></div><ul>'+''.join(f'<li>{hl(x,terms)}</li>' for x in t['points'])+'</ul></div>')
        if S.get('traps'): P.append('<div class="traps"><b>자주 나오는 함정</b><ul>'+''.join(f'<li>{esc(x)}</li>' for x in S['traps'])+'</ul></div>')
        P.append('</section>')
    for tid,tn in u['topics']:
        items=by[tid]
        if not items: continue
        P.append(f'<h3 class="topic-title" id="t{tid}">{tid} {esc(tn)}<span class="cnt">{len(items)}문항</span> {tbadge(items,LAST3)}</h3><div class="qgrid">')
        for d in items:
            b=''
            if d.get('current_change'): b+='<span class="badge chgb">현행 답 달라짐</span>'
            elif d['law_check'].get('flag'): b+='<span class="badge law">법령 확인</span>'
            if d['official_answer']=='1,2,3,4,5': b+='<span class="badge multi">전항 정답</span>'
            elif ',' in d['official_answer']: b+='<span class="badge multi">복수정답</span>'
            P.append(f'<div class="qcard"><div class="qhead"><span class="qid">제{d["round"]}회 {d["q"]}번</span><span>{2014+d["round"]-25}년{b}</span></div><img src="file://{imgp(d["image"])}"></div>')
        P.append('</div><div class="ans-title">정답과 해설 · '+esc(tn)+'</div>')
        for d in items:
            P.append(render_ans(d))
# appendix
P.append('<section class="appendix" id="appx"><h2>부록 A. 회차별 공식 정답표</h2><table><tr><th>회차</th>'+''.join(f'<th>{i}</th>' for i in range(1,21))+'</tr>')
FIRST={r:min(int(k) for k in O['rounds'][str(r)]['answers']) for r in rounds}
for half in (0,1):
    if half: P.append('<tr><th>회차</th>'+''.join(f'<th>{i}</th>' for i in range(21,41))+'</tr>')
    for r in rounds:
        a=O['rounds'][str(r)]['answers']
        first=FIRST[r]
        P.append(f'<tr><th>{r}회</th>'+''.join(f'<td>{"전항" if a[str(first+i)]=="1,2,3,4,5" else a[str(first+i)]}</td>' for i in range(half*20,half*20+20))+'</tr>')
_g={}
for r in rounds: _g.setdefault(FIRST[r],[]).append(r)
_nt=[f"{min(v)}~{max(v)}회는 {f}~{f+39}번" for f,v in sorted(_g.items(),key=lambda kv:min(kv[1]))]
P.append('</table><p style="font-size:8.4pt;color:#5b6470">번호는 과목 안 순서(1~40)입니다.'+(' 시험지 번호는 '+', '.join(_nt)+'입니다.' if any(f!=1 for f in FIRST.values()) else '')+'</p>')
P.append('<h2>부록 B. 법령 확인 목록</h2><table><tr><th>문항</th><th>관련 법령·제도</th><th class="l">확인할 내용</th></tr>')
for d in sorted(D,key=lambda d:(d['round'],d['q'])):
    if d['law_check'].get('flag'): P.append(f'<tr><td>제{d["round"]}회 {d["q"]}번</td><td class="l">{esc(d["law_check"].get("basis"))}</td><td class="l">{esc(d["law_check"].get("note"))}</td></tr>')
P.append('</table><h2>부록 C. '+('기존 정리본에서 고친 내용' if SEC=='1차' else '출제·채점 참고 사항')+'</h2><table><tr><th>문항</th><th class="l">내용</th></tr>')
for d in sorted(D,key=lambda d:(d['round'],d['q'])):
    if d.get('source_issue'): P.append(f'<tr><td>제{d["round"]}회 {d["q"]}번</td><td class="l">{esc(d["source_issue"])}</td></tr>')
P.append('</table><h2>부록 D. 출처</h2><p>문제지·최종정답: 큐넷(Q-Net) 공인중개사 자료실, 한국산업인력공단. 공공누리 제1유형(출처표시).</p></section></body></html>')
open(OUT,'w').write('\n'.join(P))
print('html written',OUT,len(D),'items')
