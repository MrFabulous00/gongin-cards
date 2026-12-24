import json,sys
R='/home/user/공인중개사/공인중개사법령및실무/'
D=json.load(open(R+'해설데이터.json'));D=D if isinstance(D,list) else (D.get('items') or list(D.values()))
D={f"{d['round']}-{d['q']:02}":d for d in D}
for i in sys.argv[1:]:
    d=D[i];print('=====',i)
    for k in ('keypoint','ask','concept','steps','choices','tip','law_check','source_issue'):
        if d.get(k): print(f'[{k}]',json.dumps(d[k],ensure_ascii=False,indent=None) if not isinstance(d[k],str) else d[k])
