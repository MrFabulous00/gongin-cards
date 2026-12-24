# 모든 칸(law_check·source_issue 포함) 문장 검색: a.py 정규식 [제외정규식] ; -s 회차-번호,.. 전체보기
import json,re,sys
R='/home/user/공인중개사/공인중개사법령및실무/'
D=json.load(open(R+'해설데이터.json'));S=json.load(open(R+'단원요약.json'))
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from w(v,p+'.'+str(k) if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from w(v,p+f'.{i}')
    elif o is not None: yield p,str(o)
A=[(f"{d['round']}-{d['q']:02}",d) for d in D]+[('S'+str(s['unit']),s) for s in S]
if sys.argv[1]=='-s':
    for i in sys.argv[2].split(','):
        for k,d in A:
            if k==i:
                print('=====',k)
                for p,t in w(d,''):
                    if p in('round','id','q'): continue
                    print(f'[{p}] {t}')
else:
    r=re.compile(sys.argv[1]);x=re.compile(sys.argv[2]) if len(sys.argv)>2 else None;n=0
    for k,d in A:
        for p,t in w(d,''):
            for s in re.split(r'(?<=다\.)\s+|\n',t):
                if r.search(s) and not(x and x.search(s)): print(f'{k} {p} | {s}');n+=1
    print('--',n)
