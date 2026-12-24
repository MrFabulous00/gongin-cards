import re,sys
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
f={'법':'도시및주거환경정비법_법률','령':'도시및주거환경정비법_시행령','칙':'도시및주거환경정비법_시행규칙'}.get(sys.argv[1],sys.argv[1])
t=open(J+f+'.txt').read()
P=re.split(r'(?m)^(?=#{2,6} )',t); d={}
for p in P:
    m=re.match(r'#+ 제(\d+조(?:의\d+)?)',p)
    if m and m[1] not in d: d[m[1]]=p
for a in sys.argv[2:]:
    b=a.split('의'); k=b[0]+'조'+('의'+b[1] if len(b)>1 else '')
    print(re.sub(r' *<(개정|신설)[^>]*>','',d.get(k,'NONE '+k)).rstrip()); print('--')
