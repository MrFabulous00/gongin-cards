import json,re
R='/home/user/공인중개사/공인중개사법령및실무/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
g={}
for l in open('r5/w01.txt'):
    m=re.match(r'\[(w\d+)\] (\d\d-\d\d) (\S+) \| (.*)',l)
    if not m: print('??',l);continue
    g.setdefault(m[2],{}).setdefault(m[3],[]).append((m[1],m[4]))
for id,fs in g.items():
    d=D[id]
    if all('따라서' in t and '정답' in t or ('모두 ' in t and '정답' in t) for f in fs.values() for _,t in f): 
        print(f"## {id} (정답줄만) {[w for f in fs.values() for w,_ in f]}");continue
    print(f"## {id} ASK {d.get('ask')}")
    for f,ws in fs.items():
        o=d
        for k in f.split('.'):o=o[int(k)] if isinstance(o,list) else o[k]
        print(f"[{f}] {'/'.join(w for w,_ in ws)}: {o}")
