"""판례 찾기: pan.py '정규식1' ['정규식2' …] [-n 개수] [-전문]
판시사항·판결요지에 모든 식이 들어 있는 대법원 민사·형사·행정 판결을 최신순으로 보여 준다. -전문 이면 본문까지 찾는다."""
import sys,re,glob,os,pickle
B='/tmp/claude-0/s/364942225450/scratchpad/gb/'; C=B+'pan.pkl'
a=[x for x in sys.argv[1:]]; n=6
if '-n' in a: i=a.index('-n'); n=int(a[i+1]); del a[i:i+2]
full='-전문' in a; a=[x for x in a if x!='-전문']
if os.path.exists(C): P=pickle.load(open(C,'rb'))
else:
    P=[]
    for f in [x for c in('민사','형사','일반행정') for x in glob.glob(B+f'prec/{c}/대법원/*.md')]:
        s=open(f,errors='replace').read(); m=re.search(r'\n#+ *(참조조문|참조판례|판례내용|전문|이유|주문)',s); P.append((os.path.basename(f)[:-3],s[:m.start()] if m else s[:3000],f))
    P.sort(key=lambda x:x[0].split('_')[1] if '_' in x[0] else '',reverse=True); pickle.dump([(x[0],x[1],x[2]) for x in P],open(C+'.%d'%os.getpid(),'wb')); os.replace(C+'.%d'%os.getpid(),C)
R=[re.compile(x) for x in a]; k=0
for nm,h,f in P:
    t=open(f,errors='replace').read() if full else h
    if all(r.search(t) for r in R):
        k+=1
        if k<=n:
            print('\n##',nm); print(re.sub(r'\n+','\n',h.split('---')[-1])[:1300].strip())
print(f'\n모두 {k}건, {min(k,n)}건 표시. 원문: {B}prec/<민사|형사|일반행정>/대법원/')
