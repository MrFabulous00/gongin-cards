import sys,re
f,n=sys.argv[1],sys.argv[2:]
t=open('/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'+f+'.txt',encoding='utf8').read()
for a in n:
    a,_,k=a.partition('@')
    m=re.search(r'^#+ 제'+a+r'\s*\(.*?(?=^#+ |\Z)',t,re.S|re.M)
    print('=====',f,a)
    if not m: print('NONE');continue
    s=re.sub(r' ?<(개정|신설|전문개정|본조신설)[^>]*>','',m.group(0))
    if k:
        s='\n'.join(l for l in s.split('\n') if re.search(k,l))
    print(s[:4000])
