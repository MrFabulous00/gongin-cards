import json,sys,re
R='/home/user/공인중개사/공인중개사법령및실무/'; D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
if sys.argv[1]=='chk':
    for l in open(sys.argv[2]):
        m=re.match(r'\[(w\d+)\] (\d\d-\d\d) (\S+) \| → O 따라서(.*)',l)
        if m:
            d=D[m[2]]
            ox=[(c.get('no') or c.get('label') or c.get('n'),c.get('ox'),c.get('why','')[:14]) for c in d['choices']]
            print(m[1],m[2],m[4].strip(),'| 공식',d.get('answer'),ox)
else:
    for q in sys.argv[1:]:
        d=D[q]; print('=====',q,'정답',d.get('answer'))
        for k,v in d.items():
            if k in('round','q','answer'):continue
            print(f'[{k}]',json.dumps(v,ensure_ascii=False) if not isinstance(v,str) else v)
