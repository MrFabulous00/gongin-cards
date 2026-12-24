import re,sys
def art(f,n,maxc=3000):
    s=open(f'/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/{f}.txt').read()
    m=re.search(r'^#+ '+re.escape(n)+r'[ (].*?(?=^#+ )',s,re.M|re.S)
    print(f'=== {f} {n}\n', re.sub(r'\n+','\n',m.group(0))[:maxc] if m else 'NONE')
for a in sys.argv[1:]:
    p=a.split(':'); art(p[0],p[1],int(p[2]) if len(p)>2 else 3000)
