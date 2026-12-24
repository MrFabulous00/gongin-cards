import re,sys
s=open('/tmp/claude-0/s/364942225450/scratchpad/gb/r6/m03.txt').read()
b=re.split(r'(?m)^(?=######## )',s)
for q in sys.argv[1:]:
    for x in b:
        if x.startswith('######## '+q+' '): print(x.strip())
