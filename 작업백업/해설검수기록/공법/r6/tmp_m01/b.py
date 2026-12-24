import re,sys
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/앞으로시행/'
def art(f,no,pat=None,n=1800):
    t=open(J+f+'.txt').read()
    i=[m.start() for m in re.finditer(r'(?m)^\s*#*\s*'+re.escape(no)+r'[ (]',t)]
    if not i: print('??',f,no); return
    s=t[i[0]:]; m=re.search(r'\n\s*#*\s*제\d+조(의\d+)?[ (]',s[5:]); s=s[:m.start()+5] if m else s
    if pat:
        k=re.search(pat,s); s=s[max(0,k.start()-100):] if k else 'NOPAT '+s
    print('=====',f,no); print(re.sub(r'\n\s*\n','\n',s[:n]))
for a in sys.argv[1:]:
    p=a.split('|'); art(p[0],p[1],p[2] if len(p)>2 and p[2] else None,int(p[3]) if len(p)>3 else 1800)
