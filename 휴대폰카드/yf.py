import sys,os; _h=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[_h,_h+'/../요약집']
from 고치기 import fix,H
import os
S=os.environ.get('SUB','부동산공법')   # 다른 과목은 SUB=과목이름 python3 …
def Y(n,L): fix(S,str(n),L,base=H+'/../요약집',name='{}단원.py')
def K(n,L): fix(S,str(n),L)
import re
def _TR(s):
    "함정 문장들(따옴표 종류와 함께)"
    o=[]
    for l in re.findall(r'TRAP\((?:\s*(?:\'(?:[^\'\\]|\\.)*\'|"(?:[^"\\]|\\.)*")\s*,?)*\s*\)',s):
        o+=[m.group(0) for m in re.finditer(r'\'(?:[^\'\\]|\\.)*\'|"(?:[^"\\]|\\.)*"',l)]
    return o
def _save(n,s):
    p=H+f'/../요약집/{S}/{n}단원.py'; exec(compile(s,p,'exec'),{'__name__':'u'}); open(p,'w').write(s)
def _find(s,a):
    c=list(dict.fromkeys(m for m in _TR(s) if re.sub('<[^>]+>','',m[1:-1]).startswith(re.sub('<[^>]+>','',a))))
    return c[0] if len(c)==1 and s.count(c[0])==1 else None
def _q(old,new): assert old[0] not in new,new; return old[0]+new+old[0]
def T(n,L):
    """요약집 함정 문장 통째로 바꾸기. L=[(태그 뺀 지금 문장의 첫머리(하나로 정해지게), 새 문장)]"""
    s=open(H+f'/../요약집/{S}/{n}단원.py').read(); k=0
    for a,b in L:
        c=_find(s,a)
        if not c: print('안 바꿈',a[:50]); continue
        s=s.replace(c,_q(c,b)); k+=1
    _save(n,s); print(n,'함정',k,'/',len(L))
def A(n,a,new):
    """요약집: 태그 뺀 첫머리가 a인 함정 바로 뒤에 새 함정을 하나 더한다"""
    s=open(H+f'/../요약집/{S}/{n}단원.py').read(); c=_find(s,a)
    if not c: print('안 더함',n,a); return
    _save(n,s.replace(c,c+','+_q(c,new))); print(n,'더함')
def TF(name,d='/tmp/claude-0/s/364942225450/scratchpad/mix/'+('s' if '공시' in S else 'g')+'/함정/'):
    """함정 바꿀 파일(L=[(지금,새)])을 요약집 단원에 넣는다"""
    g={}; exec(open(d+name+'.py').read(),g); T(re.match(r'\d+',name)[0],g['L'])
