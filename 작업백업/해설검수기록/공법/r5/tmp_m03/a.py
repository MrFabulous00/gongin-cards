import sys,re,glob
# a.py 법파일키 조1 조2 ... [@정규식 : 조 안에서 그 줄만]
D='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
k=sys.argv[1]
f=glob.glob(D+k+'.txt')
t=open(f[0],encoding='utf8').read().split('\n')
end=next((i for i,l in enumerate(t) if i>20 and re.match(r'\s*(##* *)?부\s*칙',l)),len(t))
t=t[:end]
idx=[i for i,l in enumerate(t) if re.match(r'\s*#*\s*\**제\d+조(의\d+)?[ (\*]',l)]+[len(t)]
arts={}
for a,b in zip(idx,idx[1:]):
    m=re.match(r'\s*#*\s*\**(제\d+조(의\d+)?)',t[a]); arts.setdefault(m.group(1),[]).append('\n'.join(t[a:b]))
flt=[x[1:] for x in sys.argv[2:] if x.startswith('@')]
for x in sys.argv[2:]:
    if x.startswith('@'): continue
    for s in arts.get(x,['없음 '+x]):
        ls=[l for l in s.split('\n') if l.strip()]
        if flt: ls=ls[:1]+[l for l in ls[1:] if re.search(flt[0],l)]
        print('\n'.join(l[:700] for l in ls)); print('--')
