# 해설·단원요약의 모든 문장 칸에서 정규식 검색 (ox·선택지 해설 포함 여부 선택)
import json,re,sys
D=json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json'));S=json.load(open('/home/user/공인중개사/부동산공법/단원요약.json'))
if isinstance(D,dict): D=D.get('items') or list(D.values())
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from w(v,p+'.'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from w(v,p+f'.{i}')
    elif isinstance(o,str): yield p,o
r=re.compile(sys.argv[1]); allf='-a' in sys.argv
for it in D:
    i=it['id'].replace('-공법-','-')
    for k in (['keypoint','ask','concept','steps','tip']+(['choices'] if allf else [])):
        for p,t in w(it.get(k),k):
            [print(f"[{i} {p}] {s}") for s in re.split(r"(?<=[.다요])\s+|\n",t) if r.search(s)]
for p,t in w(S,'S'):
    [print(f"[{p}] {s}") for s in re.split(r"(?<=[.다요])\s+|\n",t) if r.search(s)]
