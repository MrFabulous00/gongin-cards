"""옛 판 미리 받기: 핵심 법령의 2014년 이후 판 목록과 본문을 캐시에 넣는다"""
import subprocess,hashlib,os,sys
R='/tmp/claude-0/s/364942225450/scratchpad/jc/dl_legalize/repo'; C='/tmp/claude-0/s/364942225450/scratchpad/gb/lawat_cache/'
g=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
i,n=map(int,sys.argv[1].split('/'))
F=[f'kr/{l}/{k}.md' for l in ['국토의계획및이용에관한법률','도시개발법','도시및주거환경정비법','건축법','주택법','농지법'] for k in ['법률','시행령','시행규칙']]+['kr/주택공급에관한규칙/국토교통부령.md','kr/수도권정비계획법/시행령.md','kr/주택도시기금법/시행령.md','kr/부동산거래신고등에관한법률/법률.md']
for f in F[i::n]:
    p=C+'log_'+hashlib.md5(f.encode()).hexdigest()
    if not os.path.exists(p):
        t=g('log','--format=%H %ad','--date=short','--',f); open(p+'.t','w').write(t); os.replace(p+'.t',p)
    k=0
    for l in open(p).read().split('\n'):
        if not l or l.split()[1]<'2014-01-01': continue
        h=l.split()[0]; c=C+hashlib.md5((h+f).encode()).hexdigest()
        if not os.path.exists(c):
            t=g('show',f'{h}:{f}')
            if t: open(c+'.t'+str(os.getpid()),'w').write(t); os.replace(c+'.t'+str(os.getpid()),c)
        k+=1
    print(f,k,flush=True)
