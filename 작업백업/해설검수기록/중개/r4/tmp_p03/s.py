import pickle,re,sys
P=pickle.load(open('/tmp/claude-0/s/364942225450/scratchpad/jc/pan.pkl','rb'))
def q(tag,*rs,n=4,full=False,l=1100):
    print('\n\n=====',tag,rs);k=0
    for nm,h,f in P:
        t=open(f,errors='replace').read() if full else h
        if all(re.search(r,t) for r in rs):
            k+=1
            if k<=n: print('\n##',nm);print(re.sub(r'\n+','\n',h.split('---')[-1])[:l].strip())
    print('총',k)
exec(open(sys.argv[1]).read())
