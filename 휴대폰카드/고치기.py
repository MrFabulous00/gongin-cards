"""from 고치기 import fix; fix('부동산학개론',7,[(옛,새),...]) : 정확히 한 번 나오는 글자만 바꾼다. 하나라도 어긋나면 아무것도 바꾸지 않는다."""
import os
H=os.path.dirname(os.path.abspath(__file__))
def fix(s,u,R,base=H,name='{}.py'):
    p=f'{base}/{s}/{name.format(u)}'; t=open(p).read(); bad=[]
    for a,b in R:
        if t.count(a)!=1: bad.append((t.count(a),a[:70])); continue
        t=t.replace(a,b)
    if bad: print('안 바꿈',*bad,sep='\n'); raise SystemExit(1)
    compile(t,p,'exec'); open(p,'w').write(t); print(len(R),'곳 고침')
