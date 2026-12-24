import json,glob,collections,re
F=collections.defaultdict(list)
for p in sorted(glob.glob('r6/*_고침.json')):
    for f in json.load(open(p)): F[p[3:6]].append(f)
out=[f for n,v in F.items() for f in v if not (n=='v02')]
def c(i,f,o,n,k,r,e=''): out.append(dict(id=i,field=f,old=o,new=n,kind=k,reason=r,evidence=e))
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open('base5.json'))}
R="옛 용어를 표시 없이 썼다(2014.7.29부터 '개업공인중개사')."
for i,d in D.items():
    if d['round']!=25 or i=='25-01' or i=='25-21': continue
    t=d['concept']; f='concept'
    m=re.search(r"(?<!무등록)(?<!무등록 )중개업자",t)
    if not m:
        for k,ch in enumerate(d['choices']):
            m=re.search(r"(?<!무등록)(?<!무등록 )중개업자",ch['why'])
            if m: t=ch['why']; f=f'choices.{k}.why'; break
    if not m: continue
    a,b=m.span(); pre=t[max(0,a-1):a]; L=a; Rr=b
    # 유일해질 때까지 뒤로 늘림
    while t.count(t[L:Rr])>1: 
        if Rr<len(t): Rr+=1
        else: L-=1
    old=t[L:Rr]; j=old.index('중개업자')
    new=old[:j]+("개업공인중개사" if re.match('[A-Z]',pre) else "중개업자(현행 '개업공인중개사')")+old[j+4:]
    c(i,f,old,new,'나',R,'공인중개사법 제2조 제4호')
json.dump(out,open('r6/합침.json','w'),ensure_ascii=False,indent=1); print(len(out),collections.Counter(f['kind'] for f in out))
for f in out: print(f['id'],f['field'],'|',f['old'][:70],'→',f['new'][:120])
