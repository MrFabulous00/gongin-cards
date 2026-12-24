import json,glob
from collections import Counter
out=[]
for f in sorted(glob.glob('r13/[cd][0-9][0-9]_고침.json')):
    for x in json.load(open(f)):
        out.append(dict(x,r=13,src=f[4:7]))
def add(i,fld,old,new,kind,why,basis):
    v=dict(id=i,field=fld,old=old,new=new,kind=kind,reason=why,evidence=basis); out.append(dict(v,r=13,src='99'))
print(len(out),Counter(x['kind'] for x in out)); json.dump(out,open('r13/합침.json','w'),ensure_ascii=False,indent=1)
