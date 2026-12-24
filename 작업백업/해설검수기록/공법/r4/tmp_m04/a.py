import sys,re
f=sys.argv[1]
s=open(f'/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/{f}.txt').read()
for a in sys.argv[2:]:
    a,_,mx=a.partition(':')
    n=re.sub(r'^(\d+)-(\d+)$',r'\1조의\2',a)
    if '조' not in n:n+='조'
    m=re.search(r'(?m)^#+ *제'+n+r'[ (].*?(?=^#+ |\Z)',s,re.S)
    t=m.group(0) if m else 'NONE'
    t=re.sub(r'<(개정|신설)[^>]*>','',t)
    print('##',f,a); print(t[:int(mx or 1800)])
