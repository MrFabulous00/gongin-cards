import json,glob
from collections import Counter
out=[]
for f in sorted(glob.glob('r8/[pqr][0-9][0-9]_고침.json')):
    for x in json.load(open(f)): out.append(dict(x,r=8,src=f[3:6]))
o0=out[0]
def add(i,fld,old,new,kind,why,basis):
    v=dict(id=i,field=fld,old=old,new=new,kind=kind,reason=why,evidence=basis); out.append(dict({k:v[k] for k in ('id','field','old','new','kind','reason','evidence')},r=8,src='99'))
add('28-66','choices.4.why','넘어가지 않는다(판례).','넘어가지 않는다.','보완','결론은 맞지만 직접 판단한 판결을 찾지 못해 (판례) 표시를 뺀다(3차 기준).','96다17202(보증금에 관한 권리의무는 특단의 사정이 없으면 승계되지 않음)')
print(len(out),Counter(x['kind'] for x in out)); json.dump(out,open('r8/합침.json','w'),ensure_ascii=False,indent=1)
