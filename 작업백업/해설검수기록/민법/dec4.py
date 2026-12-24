import json,glob
from collections import Counter
out=[]
for f in sorted(glob.glob('r4/3[0-9]_고침.json')):
    k=f[3:5]
    for x in json.load(open(f)): out.append(dict(x,r=4,src=k))
print(out[0].keys())
ks=[k for k in out[0] if k not in('r','src')]
def add(i,fld,old,new,kind,why,basis):
    v=dict(id=i,field=fld,old=old,new=new,kind=kind,reason=why,evidence=basis)
    x={}
    for k in ks:
        assert k in v or k in('reason','이유','근거'),k
        x[k]=v.get(k, why if k in('reason','이유') else basis)
    out.append(dict(x,r=4,src='99'))
r="강박으로 의사결정의 자유를 완전히 빼앗긴 의사표시는 무효다. 그대로 외우면 25-48 ③(공식 O)을 X로 고를 수 있다."
b='25-48 ③, 대법원 2002다73708'
add('29-41','tip','착오·사기·강박 = 취소,','착오·사기·강박 = 취소(다만 강박으로 의사결정의 자유를 완전히 빼앗겼다면 무효),','가',r,b)
add('37-43','tip',"'취소 그룹(제한능력·착오·사기·강박)'을 표로 나눠 외운다.","'취소 그룹(제한능력·착오·사기·강박)'을 표로 나눠 외운다. 다만 강박으로 의사결정의 자유를 완전히 빼앗겼다면 무효다.",'가',r,b)
add('28-78','steps.3','청산금 지급 → 본등기.','청산금 지급과 본등기(동시이행).','보완','청산금 지급과 본등기는 동시이행이다. 같은 문항 요령과 맞춘다.','가등기담보법 제4조 제3항, 35-77 ③(O)')
print(len(out),Counter(x['kind'] for x in out)); json.dump(out,open('r4/합침.json','w'),ensure_ascii=False,indent=1)
