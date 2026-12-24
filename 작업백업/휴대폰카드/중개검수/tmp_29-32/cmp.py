import re,sys
r=sys.argv[1]; off={}
for l in open('../전체선택지.txt'):
    m=re.match(rf'{r}-(\d\d)(.) ([OX])',l)
    if m: off[(int(m[1]),m[2])]=m[3]
seen=set();c={}
for l in open(f'a{r}.txt'):
    if not l.strip(): continue
    q,*cs=l.strip().split(';'); q=int(q)
    for x in cs:
        lab,a,why=x.split(' ',2); o=off.get((q,lab)); seen.add((q,lab))
        j='?' if a=='?' else ('일치' if a==o else '다름'); c[j]=c.get(j,0)+1
        if j=='다름': print(q,lab,a,o,why)
print(c, 'missing',[k for k in off if k not in seen and k[1]!='→'],[k for k in seen if k not in off])
