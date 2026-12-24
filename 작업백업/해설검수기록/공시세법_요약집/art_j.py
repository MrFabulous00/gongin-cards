import re,sys
def art(f,ns):
    t=open(f).read()
    P=re.split(r'(?=^##### 제)',t,flags=re.M)
    for p in P:
        m=re.match(r'##### 제(\d+)조(의\d+)?',p)
        if m and int(m.group(1)) in ns:
            p=re.sub(r'<(개정|신설|전문개정)[^>]*>|\*\*','',p); print(p.strip())
ns=[]
for a in sys.argv[2:]:
    if '-' in a: x,y=a.split('-'); ns+=range(int(x),int(y)+1)
    else: ns.append(int(a))
art(sys.argv[1],ns)
