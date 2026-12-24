import re,sys
s=open('../m04.txt').read()
parts=re.split(r'(?m)^(?=######## )',s)
d={}
for p in parts:
    m=re.match(r'######## (\S+)',p)
    if m:d[m.group(1)]=p
if len(sys.argv)<2: print(len(d),list(d))
for a in sys.argv[1:]: print(d[a])
