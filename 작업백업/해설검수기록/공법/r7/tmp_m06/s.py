import sys,re
t=open('/tmp/claude-0/s/364942225450/scratchpad/gb/r7/m06.txt').read()
b=re.split(r'(?m)^(?=######## )',t)
for a in sys.argv[1:]:
    for x in b:
        if x.startswith('######## '+a): print(x.strip()+'\n')
