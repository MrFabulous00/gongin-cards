import sys,re
f,arts=sys.argv[1],sys.argv[2:]
t=open(f'/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/{f}.txt').read()
for a in arts:
    m=re.search(r'(?m)^#+ *'+re.escape(a)+r'(?![의\d]).*?(?=^#|\Z)',t,re.S)
    print('=====',f,a); print(re.sub(r'\n+','\n',m.group(0))[:4500] if m else 'NONE')
