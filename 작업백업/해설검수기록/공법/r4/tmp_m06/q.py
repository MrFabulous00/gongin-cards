import sys,re
t=open('/tmp/claude-0/s/364942225450/scratchpad/gb/r4/m06.txt').read()
p=re.split(r'(?m)^(?=########)',t)
for i in sys.argv[1:]:
    for x in p:
        if re.search(r'(?<!\d)'+i+r'(?!\d)',x.split('\n')[0]): print(x)
