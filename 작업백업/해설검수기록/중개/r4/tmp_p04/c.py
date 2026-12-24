import sys,re,glob
B='/tmp/claude-0/s/364942225450/scratchpad/jc/prec/'
no,pat=sys.argv[1],sys.argv[2]; w=int(sys.argv[3]) if len(sys.argv)>3 else 350
fs=[f for f in glob.glob(B+'*/대법원/*.md') if no in f]
print('=====',no,[f.split('/')[-1] for f in fs])
for f in fs:
    t=open(f).read(); last=-9999;k=0
    for m in re.finditer(pat,t):
        if m.start()<last+w: continue
        last=m.start();k+=1
        if k>4: break
        print('--',re.sub(r'\s+',' ',t[max(0,m.start()-w):m.end()+w]))
    if k==0: print('no match; head:',t[:300])
