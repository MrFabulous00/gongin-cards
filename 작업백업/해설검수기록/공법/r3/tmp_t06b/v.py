import json,sys
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
for q in sys.argv[1:]:
    d=D[q]; print('####',q)
    for k,v in d.items():
        if k in('round','q'):continue
        print(f'[{k}]',v if isinstance(v,(str,bool,int)) or v is None else json.dumps(v,ensure_ascii=False))
