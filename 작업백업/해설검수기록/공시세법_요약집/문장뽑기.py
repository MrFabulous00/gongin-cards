"""단원 파일의 모든 문장·표 칸·그림 글자·OX를 번호 붙여 한 줄씩: python3 문장뽑기.py 단원번호 → 문장/N단원.txt"""
import sys,runpy,re,html
sys.path.insert(0,'/home/user/공인중개사/요약집'); u=sys.argv[1]
M=runpy.run_path(f'/home/user/공인중개사/요약집/부동산공시법및세법/{u}단원.py'); o=[];n=0
cl=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s))).strip()
def add(w,s):
    global n
    for x in re.split(r'(?<=[다요까]\.)\s+|(?<=\))\.?\s+(?=[가-힣‘“])',cl(s)):
        if len(x)>3: n+=1; o.append(f'{n} [{w}] {x}')
add('LEAD',M['LEAD'])
for x in M['ORDER']: add('ORDER',x)
for tid,tn,sub,cs in M['TOPICS']:
    o.append(f'\n===== {tid} {tn}'); add('주제소개',sub)
    for c in cs:
        o.append(f"\n--- 카드: {c['t']} (refs {c['refs']})"); add('핵심',c['one']); b=c['body']
        for m in re.finditer(r'<table class="t.*?</table>|<svg.*?</svg>|<div class="(ex|trap|memo|plus|fm|calc)">.*?</div>(?:</div>)?|<p>.*?</p>',b,re.S):
            s=m.group(0)
            if s.startswith('<table'):
                R=[[cl(x) for x in re.findall(r'<t[hd]>(.*?)</t[hd]>',r,re.S)] for r in re.findall(r'<tr>(.*?)</tr>',s,re.S)]; H=R[0]
                for r in R[1:]: n+=1; o.append(f'{n} [표] '+' | '.join((f'{h}: ' if h else '')+x for h,x in zip(H,r)))
            elif s.startswith('<svg'): n+=1; o.append(f'{n} [그림] '+' / '.join(cl(x) for x in re.findall(r'<text.*?</text>',s,re.S)))
            elif s.startswith('<p>'): add('본문',s)
            elif 'trap' in s[:20] or 'calc' in s[:20]:
                k='함정' if 'trap' in s[:20] else '계산'
                if k=='계산': add(k,re.split('<ol>',s)[0])
                for x in re.findall(r'<li>(.*?)</li>',s,re.S): n+=1; o.append(f'{n} [{k}] '+cl(x))
                if k=='계산': add(k,s.split('</ol>')[-1])
            else: add({'ex':'예시','memo':'암기','plus':'덧붙임','fm':'공식'}[m.group(1)],s)
o.append('\n===== O·X')
for i,(a,b,c,d) in enumerate(M['OX'],1): n+=1; o.append(f'{n} [OX{i}] {cl(a)} → {b} / 이유: {cl(c)} / 근거 {d}')
import os; os.makedirs('문장',exist_ok=True); open(f'/tmp/claude-0/s/364942225450/scratchpad/gs/yo/문장/{u}단원.txt','w').write('\n'.join(o)); print(u,n)
