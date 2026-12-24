import re,sys
r=sys.argv[1]; P='①②③④⑤'
off={}
for l in open('../전체선택지.txt'):
    m=re.match(rf'{r}-(\d\d)(\S+?) (\S) \| (.*)',l)
    if m: off[(int(m[1]),m[2])]=(m[3],m[4])
mine={}
for l in open(f'a{r}.txt'):
    f=l.rstrip('\n').split('|')
    for k,v in re.findall(r'([1-5ㄱ-ㅎ]):(O|X|모름)',f[1]):
        mine[(int(f[0]),P[int(k)-1] if k.isdigit() else k)]=v
    if '모두 모름' in f[1]:
        for (q,k) in off:
            if q==int(f[0]) and k!='→': mine[(q,k)]='모름'
c=dict(일치=0,다름=0,모름=0)
for k,(o,t) in off.items():
    if k[1]=='→': continue
    v=mine.get(k)
    if v is None: print('빠짐',k,o,t);continue
    j='모름' if v=='모름' else('일치' if v==o else'다름'); c[j]+=1
    if j!='일치': print(j,r,*k,'공식',o,t[:int(sys.argv[2]) if len(sys.argv)>2 else 170])
print(c,'여분',[k for k in mine if k not in off])
