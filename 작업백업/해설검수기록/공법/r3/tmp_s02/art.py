import sys,re,glob
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
f=glob.glob(J+sys.argv[1])[0]
t=open(f,encoding='utf-8').read()
L=t.split('\n')
b=next((i for i,l in enumerate(L) if re.match(r'\s*부\s*칙',l) and i>200),len(L))
L=L[:b]
for a in sys.argv[2:]:
    n=a; lim=4000
    if ':' in a: n,lim=a.split(':'); lim=int(lim)
    s=[i for i,l in enumerate(L) if re.search(r'^\W*제'+n+r'(?![의\d])\s*[(（]',l) or re.search(r'^\W*제'+n+r'\s*삭제',l)]
    for i in s[:2]:
        j=i+1
        while j<len(L) and not re.search(r'^\W*제\d+조(의\d+)?\s*([(（]|삭제)',L[j]) : j+=1
        print('\n'.join(L[i:j])[:lim]); print('--')
