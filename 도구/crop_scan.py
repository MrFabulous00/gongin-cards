import json,re,sys,fitz
from cropq import run
r=sys.argv[1]; out=sys.argv[2]
S=json.load(open(f'segnum_{r}.json'))
starts=[];exp=1;hdr=set()
for i,(p,c,y0,y1,t) in enumerate(S):
    m=re.match(r'^(\d{1,2})\s?\.',t)
    if m and int(m.group(1))==exp: starts.append((exp,p,c,y0)); exp+=1
    elif exp in (1,41): hdr.add(i)
print(r,'starts',len(starts),'headers',sorted(hdr))
assert len(starts)==80
d=fitz.open(f'paper1/{r}.pdf'); bounds={}
for i,(p,c,y0,y1,t) in enumerate(S):
    if i in hdr: continue
    W=d[p].rect.width
    b=bounds.get((p,c)); 
    bounds[(p,c)]=(0 if c==0 else W/2, W/2 if c==0 else W, min(b[2],y0-2) if b else y0-2, max(b[3],y1+4) if b else y1+4)
def has(p,c,y0,y1): return any(pp==p and cc==c and y0-3<=a<y1 and i not in hdr for i,(pp,cc,a,b,t) in enumerate(S))
info=run(int(r),starts,bounds,f'paper1/{r}.pdf',out,has)
json.dump(info,open(f'{out}/{r}_info.json','w'))
print('done',len(info))
