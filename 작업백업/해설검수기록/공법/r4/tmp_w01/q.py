import json,sys
R='/home/user/공인중개사/부동산공법/'; D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
for i in sys.argv[1:]:
    d=D[i]; print('\n####',i,d.get('official_answer'))
    for k in('ask','keypoint','concept','steps','tip'): print(f'[{k}]',d.get(k))
    for n,c in enumerate(d['choices']): print(f'  ({n})',c.get('ox'),c['why'])
    l=d.get('law_check'); 
    if l: print('[law]',l.get('flag'),l.get('note'))
