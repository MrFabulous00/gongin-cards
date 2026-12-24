import re,sys,glob
B='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
def art(law,no,n=2500):
    t=open(B+law+'.txt').read()
    L=t.split('\n'); 
    idx=[i for i,x in enumerate(L) if re.match(r'\W*제'+no+r'(\(|\s|$)',x)]
    for i in idx[:1]:
        j=i+1
        while j<len(L) and not re.match(r'\W*제\d+조(의\d+)?(\(|\s\()',L[j]) : j+=1
        s=re.sub(r'\n\s*\n','\n','\n'.join(L[i:j])); s=re.sub(r'\s*<(개정|신설)[^>]*>|\s*\[(개정|신설)[^\]]*\]','',s)
        print(f'=== {law} {s[:n]}')
    if not idx: print('없음',law,no)
for a in sys.argv[1:]:
    p=a.split(':'); 
    for no in p[1].split(','): art(p[0],no,int(p[2]) if len(p)>2 else 2500)
