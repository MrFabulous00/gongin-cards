# python3 build.py  : 과목마다 핵심모음.txt, 전체선택지.txt
import sys,re,html,os,json
P='/home/user/공인중개사/요약집'; sys.path.insert(0,P); os.chdir(P)
import 도움
strip=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',re.sub(r'<sup>(.*?)</sup>',r'^(\1)',s)))).strip()
X='/tmp/claude-0/s/364942225450/scratchpad/mix/'
def wrap(f,k): return lambda *a,**kw: '\x01'+k+f(*a,**kw)+'\x01E'
for s,d,n in (('부동산학개론','h',8),('민법','m',11),('공인중개사법령및실무','j',12)):
    os.makedirs(X+d+'/검수',exist_ok=True); out=[]; cards=0; memos=0; srcm=0
    for i in range(1,n+1):
        src=open(f'{s}/{i}단원.py').read(); assert 'from 도움 import *' in src
        srcm+=len(re.findall(r'(?<!\w)MEMO\(',src))+src.count('class="memo"')
        src=src.replace('from 도움 import *','from 도움 import *\nMEMO=__m;FM=__f',1)
        g={'__m':wrap(도움.MEMO,'M'),'__f':wrap(도움.FM,'F'),'__name__':'u'}; exec(compile(src,f'{i}단원','exec'),g)
        out.append(f'\n##### {i}단원 {g["NAME"]}')
        for v in g['TOPICS']:
            for c in v[3]:
                cards+=1; out+= [f'[{i}·{v[0]}] {strip(c["t"])}','  핵심: '+strip(c['one'])]
                for k,m in re.findall('\x01([MF])(.*?)\x01E',c['body'],re.S):
                    memos+=k=='M'; out.append(('  ' if k=='M' else '  공식: ')+strip(m).replace('암기 ','암기: ',1))
    open(X+d+'/핵심모음3.txt','w').write('\n'.join(out))
    L=[]
    for q in json.load(open(f'../{s}/해설데이터.json')):
        for c in q['choices']: L.append(f"{q['round']}-{q['q']:02}{c['label']} {c['ox']} | {c['why']}")
    open(X+d+'/전체선택지.txt','w').write('\n'.join(L))
    print(s,'카드',cards,'암기',memos,'원본 암기',srcm,'선택지',len(L),'크기',os.path.getsize(X+d+'/핵심모음.txt'))
