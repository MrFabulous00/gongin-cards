import pickle,re,sys
P=pickle.load(open('/tmp/claude-0/s/364942225450/scratchpad/jc/pan.pkl','rb'))
# 줄마다: 식1 ;; 식2 ;; ... @n   앞에 ! = 전문
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    n=5
    m=re.search(r'@(\d+)$',l)
    if m: n=int(m[1]); l=l[:m.start()].strip()
    full=l.startswith('!'); l=l.lstrip('!')
    R=[re.compile(x.strip()) for x in l.split(';;')]
    H=[]
    for nm,h,f in P:
        t=open(f,errors='replace').read() if full else h
        if all(r.search(t) for r in R): H.append((nm,h,t))
    print('\n#### %s  %d건'%(l,len(H)))
    for nm,h,t in H[:n]:
        a=re.search(r'판시사항(.*?)(## 판결요지|$)',h,re.S); print('*',nm,'|',re.sub(r'\s+',' ',a[1] if a else h[:300])[:350])
        if '요지' in h or full:
            b=t if full else h.split('판결요지')[-1]
            seen=-1
            for r in R[-1:]:
                for i,mm in enumerate(r.finditer(b)):
                    if mm.start()<seen: continue
                    print('   >',re.sub(r'\s+',' ',b[max(0,mm.start()-250):mm.end()+300])); seen=mm.end()+300
                    if i>2: break
