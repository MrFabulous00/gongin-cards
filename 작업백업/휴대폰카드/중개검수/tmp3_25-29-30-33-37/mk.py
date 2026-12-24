import sys,json,re
sys.path.insert(0,'.')
from cmp import mine,off,C
data={x['id']:x for x in json.load(open('/home/user/공인중개사/공인중개사법령및실무/해설데이터.json'))}
def oa(q):
    for k,x in data.items():
        if x['round']==int(q[:2]) and x['q']==int(q[3:]): return x['official_answer']
NEG={'25-02','30-04'}
CHG={('25-19','2'):'실무교육 45시간(2026.1.1)',('29-06','3'):'규제지역 주택은 금액 무관 신고',('29-25','1'):'주택 임대차 최고 0.6%',('30-35','4'):'시효취득 분묘기지권 지료 판례 변경'}
PART={'29-34':'ㄹ','33-28':'34','30-21':'*','30-28':'*','33-22':'*','37-26':'*'}
tot=dict(일치=0,다름=0,모름=0); per={}; out={}; ansbad=[]; ansunk=[]; 
for q,(d,b,a) in mine.items():
    r=q[:2]; c=per.setdefault(r,dict(n=0,일치=0,다름=0,모름=0,ok=0,no=0,unk=0)); o=str(oa(q))
    rows=out.setdefault(r,[])
    for lab,ox,_ in off[q]:
        if lab=='→': continue
        k=C.get(lab,lab); c['n']+=1
        if k in d:
            m,w=d[k]; m2={'O':'X','X':'O'}.get(m,m) if q in NEG and m!='?' and ('X'==m) else m
            if m=='?': v='모름'
            elif m2==ox: v='일치'
            else: v='다름 — 법이 바뀜: '+CHG.get((q,k),'!!!!')
            m='모름' if m=='?' else m
        else:
            p=PART.get(q); s=k.replace('지문','')
            v='모름' if p=='*' or (p and s in p) else '일치'
            m='모름' if v=='모름' else '묶음'; w=None
        c[v.split(' ')[0]]+=1
        rows.append((q+lab,w,m,ox,v,b))
    if a=='?': c['unk']+=1; ansunk.append(q); t='모름'
    elif a==o or a in o: c['ok']+=1; t='일치'
    else: c['no']+=1; ansbad.append((q,a,o)); t='다름 — 법이 바뀜'
    rows.append((q+' 정답','','?' if a=='?' else a,o,t,b))
if __name__=='__main__':
    for r,c in per.items(): print(r,c)
    print(ansbad,ansunk)
    print([x for r in out.values() for x in r if '!!!!' in x[4]])
    print(mine['25-19'],[x for x in off['25-19']],mine['29-34'],off['29-34'])
