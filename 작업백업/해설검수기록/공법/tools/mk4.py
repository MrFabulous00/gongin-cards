import json,re,os,random
os.makedirs('r4',exist_ok=True); J=json.load
D=J(open('base3.json')); S=J(open('sum3.json')); key=lambda d:f"{d['round']}-{d['q']:02}"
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
# w 이유 문장
W=[]
pat=r'때문|므로|(아|어|여|라)서[ ,]|위해|취지|까닭|이유|탓|덕분|보호하려|막으려|하려고'
for d in D:
    for f,t in rows(d):
        if f in('ask','law_check'): continue
        for s in sent(t):
            if re.search(pat,s): W.append(f"{key(d)} {f} | {s}")
for s in S:
    for f,t in srows(s):
        for x in sent(t):
            if re.search(pat,x): W.append(f"S{s['unit']} {f} | {x}")
n=3; 
for i in range(n):
    L=W[len(W)*i//n:len(W)*(i+1)//n]; open(f'r4/w0{i+1}.txt','w').write('\n'.join(f"[w{len(W)*i//n+j+1}] {x}" for j,x in enumerate(L)))
print('이유',len(W))
# g 옛 규정·서식
G=[d for d in D if d['law_check']['flag'] or re.search('출제 당시|현행|서식|신고서|확인·설명서|개정',' '.join(t for _,t in rows(d)))]
random.seed(5); random.shuffle(G)
for i in range(3):
    L=G[i::3]; open(f'r4/g0{i+1}.txt','w').write('\n\n'.join(f"######## {key(d)} (주제 {d['topic']}) 공식정답 {d['official_answer']}\n"+'\n'.join(f'[{f}] {t}' for f,t in rows(d)) for d in L))
print('옛규정',len(G))
# h 지문 → 요령
T=[f"{key(d)} {f} | {s}" for d in sorted(D,key=lambda d:[int(x) for x in d['topic'].split('-')]) for f,t in rows(d) if f in('keypoint','tip') for s in sent(t)]
for s in S: T+= [f"S{s['unit']} {f} | {x}" for f,t in srows(s) for x in sent(t)]
open('r4/요령전체.txt','w').write('\n'.join(T)); print('요령',len(T))
A=open('전체선택지.txt').read().split('\n')
for i,(a,b) in enumerate(((25,28),(29,31),(32,34),(35,37))):
    L=[x for x in A if a<=int(x[:2])<=b]; open(f'r4/h0{i+1}.txt','w').write('\n'.join(L)); print('지문',i+1,len(L))
# c
F=J(open('r3/합침.json')); ix={key(d):d for d in D}; ix.update({f"S{s['unit']}":s for s in S})
o=[]
for f in F:
    v=ix[f['id']]
    for k in f['field'].split('.'): v=v[int(k)] if isinstance(v,list) else v[k]
    o.append(f"#### {f['id']} {f['field']}\n지금: {v}\n바뀐 말: {f['old']} → {f['new']}\n까닭: {f['reason']} ({f.get('evidence','')})")
open('r4/c01.txt','w').write('\n\n'.join(o)); print('바뀐칸',len(o))
# m 섞어 읽기 (단원요약도 나눠), k 한 줄 요령
def mix(rn,seed,n=6):
    X=D[:]; random.seed(seed); random.shuffle(X); Y=S[:]; random.shuffle(Y)
    for i in range(n):
        L=X[i::n]; t='\n\n'.join(f"######## {key(d)} (주제 {d['topic']}) 공식정답 {d['official_answer']}"+(' [현행 답 달라짐]' if d.get('current_change') else '')+'\n'+'\n'.join(f'[{f}] {x}' for f,x in rows(d)) for d in L)
        for s in Y[i::n]: t+=f"\n\n######## 단원요약 S{s['unit']}\n"+'\n'.join(f'[{f}] {x}' for f,x in srows(s))
        open(f'{rn}/m0{i+1}.txt','w').write(t); print('m',i+1,len(L),len(t))
mix('r4',41)
K=[x for x in open('r4/요령전체.txt').read().split('\n')]
for i in range(2): 
    L=K[len(K)*i//2:len(K)*(i+1)//2]; open(f'r4/k0{i+1}.txt','w').write('\n'.join(L)); print('k',len(L))
