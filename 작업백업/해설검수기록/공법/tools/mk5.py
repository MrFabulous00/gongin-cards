# mk5.py <이전n> <이번n> <seed> : 다음 차수 파일(m 섞기, h 단원별 지문→요령, c 바뀐 칸)
import json,re,os,random,sys
a,b,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); R=f'r{b}'; os.makedirs(R,exist_ok=True)
D=json.load(open(f'base{a}.json')); S=json.load(open(f'sum{a}.json')); key=lambda d:f"{d['round']}-{d['q']:02}"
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
T=[f"{key(d)} {f} | {s}" for d in sorted(D,key=lambda d:[int(x) for x in d['topic'].split('-')]) for f,t in rows(d) if f in('keypoint','tip') for s in sent(t)]
for s in S: T+=[f"S{s['unit']} {f} | {x}" for f,t in srows(s) for x in sent(t)]
open(R+'/요령전체.txt','w').write('\n'.join(T))
for i,us in enumerate(([1,2,3],[4],[5,6],[7,8])):
    L=[f"{key(d)}{c['label']} {c['ox']} | {c['why']}" for d in D if int(d['topic'].split('-')[0]) in us for c in d['choices']]; open(f'{R}/h0{i+1}.txt','w').write('\n'.join(L)); print('h',i+1,len(L))
random.seed(seed); X=D[:]; random.shuffle(X); Y=S[:]; random.shuffle(Y); n=6
for i in range(n):
    L=X[i::n]; t='\n\n'.join(f"######## {key(d)} (주제 {d['topic']}) 공식정답 {d['official_answer']}"+(' [현행 답 달라짐]' if d.get('current_change') else '')+'\n'+'\n'.join(f'[{f}] {x}' for f,x in rows(d)) for d in L)
    for s in Y[i::n]: t+=f"\n\n######## 단원요약 S{s['unit']}\n"+'\n'.join(f'[{f}] {x}' for f,x in srows(s))
    open(f'{R}/m0{i+1}.txt','w').write(t); print('m',i+1,len(L),len(t))
F=json.load(open(f'r{a}/합침.json')); ix={key(d):d for d in D}; ix.update({f"S{s['unit']}":s for s in S}); o=[]
for f in F:
    v=ix[f['id']]
    for k in f['field'].split('.'): v=v[int(k)] if isinstance(v,list) else v[k]
    o.append(f"#### {f['id']} {f['field']}\n지금: {v}\n바뀐 말: {f['old']} → {f['new']}\n까닭: {f['reason']} ({f.get('evidence','')})")
open(R+'/c01.txt','w').write('\n\n'.join(o)); print('바뀐칸',len(o),len('\n'.join(o)))
