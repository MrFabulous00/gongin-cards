import subprocess,re,os,sys
from concurrent.futures import ThreadPoolExecutor as T
J='/tmp/claude-0/s/364942225450/scratchpad/gb/'; R=J+'dl_legalize/repo'; O=J+'법조문/'; TODAY='2026-12-22'
g=lambda *a:subprocess.run(['git','-C',R,'-c','core.quotepath=off',*a],capture_output=True,text=True).stdout
L='''국토의계획및이용에관한법률 도시개발법 도시및주거환경정비법 건축법 주택법 농지법 빈집및소규모주택정비에관한특례법 개발제한구역의지정및관리에관한특별조치법 도시공원및녹지등에관한법률 수도권정비계획법 토지이용규제기본법 택지개발촉진법 산업입지및개발에관한법률 도시재정비촉진을위한특별법 도시재생활성화및지원에관한특별법 노후계획도시정비및지원에관한특별법 공익사업을위한토지등의취득및보상에관한법률 공공주택특별법 민간임대주택에관한특별법 공동주택관리법 건축물관리법 건축물의분양에관한법률 건축물의피난ㆍ방화구조등의기준에관한규칙 건축물의설비기준등에관한규칙 건축물의구조기준등에관한규칙 도시ㆍ군계획시설의결정ㆍ구조및설치기준에관한규칙 주택공급에관한규칙 주택건설기준등에관한규정 주택건설기준등에관한규칙 공동주택분양가격의산정등에관한규칙 도시및주거환경정비등기규칙 부동산거래신고등에관한법률 주차장법 산지관리법 도로법 하천법 항만법 수산자원관리법 자연공원법 문화유산의보존및활용에관한법률 행정기본법 행정절차법 재건축초과이익환수에관한법률 녹색건축물조성지원법 한국농어촌공사및농지관리기금법 농어촌정비법 민법 집합건물의소유및관리에관한법률 주택도시기금법 소득세법 초고층및지하연계복합건축물재난관리에관한특별법'''.split()
fs=[f for l in L for f in g('ls-tree','-r','--name-only','HEAD','kr/'+l+'/').split('\n') if f.endswith('.md')]
if len(sys.argv)>1: a,b=map(int,sys.argv[1].split('/')); fs=[f for f in fs if not os.path.exists(O+'_'.join(f[3:-3].split('/'))+'.txt')][a::b]
def one(f):
    n='_'.join(f[3:-3].split('/')); out=[]; got=None; fut=[]
    for h in g('log','--format=%H','-n','8','--',f).split():
        t=g('show',f'{h}:{f}')
        e=re.search(r'시행일자: (\S+)',t); p=re.search(r"공포번호: '?(\S+?)'?\n",t); d=re.search(r'공포일자: (\S+)',t)
        if not e: continue
        e=e[1].strip("'"); out.append((e,p and p[1]))
        if e<=TODAY: got=t; break
        fut.append((e,t))
    x=lambda t:'\n'.join(re.sub(r'\\([.\-*_\[\]()~])',r'\1',l).strip() for l in t.split('\n') if l.strip())
    if got: open(O+n+'.txt','w').write(x(got))
    for e,t in fut: open(O+'앞으로시행/'+n+'_'+e+'.txt','w').write(x(t))
    return n,out,bool(got)
os.makedirs(O+'앞으로시행',exist_ok=True)
with T(12) as p:
    for r in p.map(one,fs): print(*r)
