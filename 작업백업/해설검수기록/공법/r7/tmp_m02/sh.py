import re,sys
t=open('/tmp/claude-0/s/364942225450/scratchpad/gb/r7/m02.txt').read()
parts=re.split(r'(?m)^(?=######## )',t)
for q in sys.argv[1:]:
    for p in parts:
        if p.startswith('######## '+q): print(p)
