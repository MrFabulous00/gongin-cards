"""그때 시행 중이던 법령 보기: lawat.py <법이름(붙여쓰기)> <법률|시행령|시행규칙|대법원규칙> <YYYY-MM-DD> ['조문 정규식' [줄수]]
예) lawat.py 공인중개사법 시행령 2019-10-26 '제28조 ' 20"""
import subprocess,re,sys,os,hashlib
R='/tmp/claude-0/s/364942225450/scratchpad/gb/dl_legalize/repo'; C='/tmp/claude-0/s/364942225450/scratchpad/gb/lawat_cache/'; os.makedirs(C,exist_ok=True)
g=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
law,kind,day=sys.argv[1:4]; f=f'kr/{law}/{kind}.md'; got=None; got2=None
lp=C+'log_'+hashlib.md5(f.encode()).hexdigest()
for l in (open(lp).read() if os.path.exists(lp) else g('log','--format=%H %ad','--date=short','--',f)).split('\n'):
    if not l: continue
    h,ad=l.split(); 
    if ad>day: continue
    c=C+hashlib.md5((h+f).encode()).hexdigest()
    if os.path.exists(c): t=open(c).read()
    else: t=g('show',f'{h}:{f}'); open(c+str(os.getpid()),'w').write(t); os.replace(c+str(os.getpid()),c)
    e=re.search(r"시행일자: '?(\d{4}-\d\d-\d\d)",t); q=re.search(r"공포일자: '?(\d{4}-\d\d-\d\d)",t)
    if ad<'2013-01-01' and got: break
    if e and e[1]<=day and (not got or (e[1],q[1])>best): got=t; best=(e[1],q[1])
    if e and e[1]<=day and (not got2 or (q[1],e[1])>best2): got2=t; best2=(q[1],e[1])
if not got: print('그날 시행 중인 판을 못 찾음'); sys.exit()
def show(got,e,q):
    print(f"[{law} {kind}] 시행 {e}, 공포 {q}, 번호 {re.search(r'공포번호: (.*)',got)[1]}")
    L=[re.sub(r'\\([.\-*_\[\]()~])',r'\1',x).strip() for x in got.split('\n') if x.strip()]
    if len(sys.argv)>4:
        n=int(sys.argv[5]) if len(sys.argv)>5 else 15
        for i,x in enumerate(L):
            if re.search(sys.argv[4],x) and (x.startswith('#') or len(sys.argv)>5): print('\n'.join(L[i:i+n])); print('--')
    else: print('\n'.join(L[14:]))
show(got,best[0],best[1])
if got2!=got and len(sys.argv)>4: print('\n==== 주의: 시행일이 엇갈리는 판이 또 있다. 아래는 공포가 더 늦은 판. 두 판을 견주고 부칙으로 판단한다'); show(got2,best2[1],best2[0])
