import json,glob
from collections import Counter
out=[]
for f in sorted(glob.glob('r3/[0-9][0-9]_고침.json')):
    k=f[3:5]
    for x in json.load(open(f)):
        if k=='08' and x['id'] in('26-66','28-70'): continue
        out.append(dict(x,r=3,src=k))
print(len(out),Counter(x['kind'] for x in out)); json.dump(out,open('r3/합침.json','w'),ensure_ascii=False,indent=1)
