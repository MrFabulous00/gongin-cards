import json,glob
from collections import Counter
out=[]
for f in sorted(glob.glob('r10/[abcr][0-9][0-9]_고침.json')):
    for x in json.load(open(f)): out.append(dict(x,r=10,src=f[4:7]))
def add(i,fld,old,new,kind,why,basis):
    v=dict(id=i,field=fld,old=old,new=new,kind=kind,reason=why,evidence=basis); out.append(dict(v,r=10,src='99'))
b='65다2189·92다51280·67다954 판결요지'
w='소유자가 청구하지 못하는 이유를 선택지 풀이(판결의 이유)와 맞춘다.'
add('36-55','concept','다만 시효완성자의 점유는 정당한 점유로 평가된다. 그래서','다만 소유자는 시효완성자에게 등기를 넘겨줄 의무가 있다. 그래서','보완',w,b)
add('36-55','steps.2','乙의 점유는 정당한 점유 → 甲은','甲은 乙에게 등기를 넘겨줄 의무가 있음 → 甲은','보완',w,b)
add('34-55','concept','시효가 완성된 점유자는 등기 전이라도 점유할 권리가 있다.','시효가 완성되면 소유자는 점유자에게 등기를 넘겨줄 의무가 있다.','보완',w,b)
add('27-53','concept','과실: 자기 것이라고 믿은 선의의 점유자는','과실: 자기에게 권리가 있다고 믿은 선의의 점유자는','보완','29-58과 같은 좁은 뜻풀이다. 같은 문항 ②에 선의 타주점유가 나온다.','99다63350 판결요지 [1]')
add('33-42','concept','예: 보험사고를 꾸며','제103조 위반의 예: 보험사고를 꾸며','보완','효력규정 설명 바로 뒤에 있어 효력규정 위반의 예로 읽힐 수 있다.','33-42 ⑤')
print(len(out),Counter(x['kind'] for x in out)); json.dump(out,open('r10/합침.json','w'),ensure_ascii=False,indent=1)
