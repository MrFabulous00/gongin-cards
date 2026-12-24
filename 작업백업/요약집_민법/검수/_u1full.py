import pickle,re,sys
P=pickle.load(open('/tmp/claude-0/s/364942225450/scratchpad/mc/pan.pkl','rb'))
R=[re.compile(x) for x in sys.argv[2:]]; w=int(sys.argv[1]); k=0
for nm,h,f in P:
    t=open(f,errors='replace').read()
    m=R[0].search(t)
    if m and all(r.search(t[max(0,m.start()-w):m.end()+w]) for r in R[1:]):
        k+=1
        if k<=12: print('##',nm,'|',t[max(0,m.start()-w):m.end()+w].replace('\n',' '),'\n')
print(k)
