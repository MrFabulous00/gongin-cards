import sys,re
t=open('r7/m03.txt').read()
p=re.split(r'(?m)^(?=######## )',t)
for a in sys.argv[1:]:
    for x in p:
        if re.match(r'######## \D*'+re.escape(a)+r'\b',x): print(x)
