import json,sys
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
for i in sys.argv[1:]:
    d=D[i]; print('=====',i,'정답',d.get('answer'))
    for k,v in d.items():
        if k in('round','q','answer'):continue
        print(f'[{k}]',json.dumps(v,ensure_ascii=False)[:2500])
