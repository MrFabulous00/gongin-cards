import json,glob
from collections import Counter
out=[]
for f in sorted(glob.glob('r11/[0-9][0-9]_고침.json')):
    for x in json.load(open(f)):
        if x['id']=='37-63' and x['field']=='concept':
            x=dict(x,old="건물 소유자는 건물 철거만으로 땅의 점유를 풀게 되므로, 그 사람에게 따로",new="건물 소유자에게는 건물 철거와 땅의 인도를 청구하면 되고, 철거 의무 속에는 건물에서 나갈 의무도 들어 있다. 그래서 그 사람에게 따로",evidence=x['evidence']+' / 98다57457 판결요지(철거와 대지 인도를 청구할 수 있을 뿐)')
        out.append(dict(x,r=11,src=f[4:6]))
def add(i,fld,old,new,kind,why,basis):
    v=dict(id=i,field=fld,old=old,new=new,kind=kind,reason=why,evidence=basis); out.append(dict(v,r=11,src='99'))
add('34-58','concept','집을 쓰는 권리(용익물권)이면서','남의 부동산을 쓰는 권리(용익물권)이면서','보완','36-52·29-53과 같은 좁은 뜻풀이다.','민법 제303조 제1항')
print(len(out),Counter(x['kind'] for x in out)); json.dump(out,open('r11/합침.json','w'),ensure_ascii=False,indent=1)
