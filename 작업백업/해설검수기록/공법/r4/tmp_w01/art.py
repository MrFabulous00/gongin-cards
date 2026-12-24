import re,sys
J='/tmp/claude-0/s/364942225450/scratchpad/gb/'
# usage: art.py 파일 조 [max]
f,rest=sys.argv[1],sys.argv[2:]
t=open(J+'법조문/'+f+'.txt').read()
i=t.find('\n부칙'); 
for a in rest:
    a,_,m=a.partition(':'); m=int(m or 1800)
    ms=[x.start() for x in re.finditer(r'(?m)^\W*제'+a.replace('의','조의') .replace('조의','조의')+(r'' if '의' in a else '조')+r'(?=[ (])',t)]
    print('=====',f,a,len(ms))
    if ms:
        s=ms[0]; e=re.compile(r'(?m)^\W*제\d+조(의\d+)?[ (]').search(t,s+5); print(t[s:(e.start() if e else s+m)][:m].strip())
