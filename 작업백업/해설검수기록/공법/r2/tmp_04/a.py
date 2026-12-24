# a.py [-d date] law kind art... : current or dated article text
import sys,re,subprocess,glob
J='/tmp/claude-0/s/364942225450/scratchpad/gb'
N={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
a=sys.argv[1:];d=None
if a[0]=='-d': d=a[1];a=a[2:]
law=N.get(a[0],a[0]);k=K.get(a[1],a[1])
if d: t=subprocess.run(['python3',J+'/tools/lawat.py',law,k,d],capture_output=True,text=True).stdout.split('\n')
else: t=[x.strip() for x in open(f'{J}/법조문/{law}_{k}.txt')]
if d:print(t[0])
for art in a[2:]:
    on=False
    for x in t:
        m=re.match(r'^#*\s*(제\d+조(?:의\d+)?)\s*(\(|삭제|<|\[|$)',x)
        if m:
            if on: break
            on = m[1]==art
        if on and x: print(x)
    print('---')
