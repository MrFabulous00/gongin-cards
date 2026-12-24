import json,sys,re
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
S={'S'+str(s['unit']):s for s in json.load(open(R+'단원요약.json'))}
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from w(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from w(v,f'{p}.{i}')
    elif isinstance(o,bool): yield p,o
    elif isinstance(o,str) and o and not re.search(r'(^|\.)(id|image|label|topic|question_type)$',p): yield p,o
if __name__=='__main__':
    if sys.argv[1]=='-g':
        r=re.compile(sys.argv[2])
        for d in (D,S):
            for i in d:
                for p,t in w(d[i],''):
                    if isinstance(t,str):
                        for s in re.split(r"(?<=[.다요])\s+|\n",t):
                            if r.search(s): print(f'[{i} {p}] {s}')
    else:
        for i in sys.argv[1:]:
            print('=====',i)
            for p,t in w((D if i in D else S)[i],''): print(f'[{p}] {t}')
