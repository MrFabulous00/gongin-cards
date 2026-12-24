import sys,re
t=open('/tmp/claude-0/s/364942225450/scratchpad/gb/r4/m01.txt').read()
p=re.split(r'(?m)^(?=######## )',t)
for a in sys.argv[1:]:
    for x in p:
        if re.match(r'######## '+a+r'\b',x): print(x)
