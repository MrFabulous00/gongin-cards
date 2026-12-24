import json,re,os,random
os.makedirs('r7',exist_ok=True); J=json.load
D=J(open('base6.json')); S=J(open('sum6.json')); key=lambda d:f"{d['round']}-{d['q']:02}"
D.sort(key=lambda d:(d['round'],d['q']))
open('전체선택지.txt','w').write('\n'.join(f"{key(d)}{c['label']} {c['ox']} | {c['why']}" for d in D for c in d['choices']))
def rows(d):
    r=[('keypoint',d['keypoint']),('ask',d['ask']),('concept',d['concept'])]+[(f'steps.{i}',s if isinstance(s,str) else json.dumps(s,ensure_ascii=False)) for i,s in enumerate(d['steps'] or [])]
    r+=[(f'choices.{i}.why',f"{c['label']} {c['ox']} {c['why']}") for i,c in enumerate(d['choices'])]+[('tip',d['tip'])]
    if d['law_check']['flag']: r.append(('law_check',d['law_check']['basis']+' / '+d['law_check']['note']))
    return r
def srows(s):
    out=[('overview',s['overview'])]
    def w(o,p):
        if isinstance(o,dict): [w(v,p+'.'+k) for k,v in o.items()]
        elif isinstance(o,list): [w(v,p+'.'+str(i)) for i,v in enumerate(o)]
        elif isinstance(o,str): out.append((p,o))
    for k in ('keywords','topics','traps'): w(s[k],k)
    return out
sent=lambda t:[s for s in re.split(r'(?<=[다요]\.)\s+|\n',t) if s.strip()]
random.seed(77); M=D[:]; random.shuffle(M); U=[12,1,11,2,10,3,9,4,8,5,7,6]
ixs={int(s['unit']):s for s in S}
for i in range(6):
    L=M[i::6]; t='\n\n'.join(f"######## {key(d)} (주제 {d['topic']}) 공식정답 {d['official_answer']}\n"+'\n'.join(f'[{f}] {t}' for f,t in rows(d)) for d in L)
    for u in U[2*i:2*i+2]: t+=f"\n\n######## 단원요약 S{u}\n"+'\n'.join(f'[{f}] {x}' for f,x in srows(ixs[u]))
    open(f'r7/m0{i+1}.txt','w').write(t); print(len(L),U[2*i:2*i+2])
# c
F=J(open('r6/합침.json')); ix={key(d):d for d in D}; ix.update({f"S{s['unit']}":s for s in S})
o=[]
for f in F:
    v=ix[f['id']]
    for k in f['field'].split('.'): v=v[int(k)] if isinstance(v,list) else v[k]
    o.append(f"#### {f['id']} {f['field']}\n지금: {v}\n바뀐 말: {f['old']} → {f['new']}\n까닭: {f['reason']} ({f.get('evidence','')})")
open('r7/c01.txt','w').write('\n\n'.join(o)); print('바뀐칸',len(o))
