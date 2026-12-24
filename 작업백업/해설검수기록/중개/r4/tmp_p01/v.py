import json,sys
R='/home/user/공인중개사/공인중개사법령및실무/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
for i in sys.argv[1:]:
    d=D[i]; print('=====',i)
    for k in('ask','keypoint','concept','tip'): print(k,':',d.get(k))
    for j,c in enumerate(d['choices']): print(' ',j,c.get('ox'),c.get('why'))
