import re,sys
C={'①':'1','②':'2','③':'3','④':'4','⑤':'5'}
def off(h):
    d={}
    for l in open('/tmp/claude-0/s/364942225450/scratchpad/mix/j/전체선택지.txt',encoding='utf8'):
        m=re.match(rf'{h}-(\d\d)(.) (\S+) \| (.*)',l)
        if m: d[(m[1],C.get(m[2],m[2]))]=(m[3],m[4])
    return d
def picks(h):
    r=[]
    for l in open(f'p{h}.txt',encoding='utf8'):
        l=l.rstrip('\n')
        a,b,c=l.split(' ',2); q,o=a.split('-'); r.append((q,o,b,c))
    return r
if __name__=='__main__':
    h=sys.argv[1]; d=off(h); p=picks(h); seen=set(); n={}
    for q,o,b,c in p:
        t=d.get((q,o)); seen.add((q,o))
        g=re.sub(r'\(.*','',b).replace('끌림:','')
        if t is None: print('NO',q,o,b);continue
        k='모름' if g=='?' else ('일치' if g==t[0] else '다름'); n[k]=n.get(k,0)+1
        if k!='일치' and (k=='다름' or len(sys.argv)>2): print(k,q,o,b,'|',t[0],t[1][:170],'##',c)
    print(n,'빠짐',[x for x in d if x not in seen and x[1]!='→'])
