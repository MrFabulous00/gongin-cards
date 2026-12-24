import sys,re,glob
# usage: art.py file art [art...]
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
f=glob.glob(J+sys.argv[1])[0]
t=open(f,encoding='utf-8').read().split('\n')
for a in sys.argv[2:]:
    p=re.compile(r'^\W*'+a+r'(?!의)\s*[\(（ ]')
    hit=[i for i,l in enumerate(t) if p.match(l)]
    if not hit: print('##없음',a); continue
    i=hit[0]; out=[t[i]]
    j=i+1
    while j<len(t) and not re.match(r'^\W*제\d+조(의\d+)?\s*[\(（ ]',t[j]) and j-i<90: out.append(t[j]); j+=1
    print('\n'.join(x for x in out if x.strip())); print('-----')
