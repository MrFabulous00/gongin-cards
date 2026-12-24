import re,sys
r=sys.argv[1]
off={}
for l in open('전체선택지.txt'):
    m=re.match(r'(\d\d)-(\d\d)(\S+) (\S+) \| (.*)',l)
    if m and m[1]==r and m[3]!='→': off[(m[2],m[3])]=(m[4],m[5])
mine={}
for l in open(f'tmp_33-37/{r}.txt'):
    a=l.rstrip('\n').split(' ',3); mine[(a[0],a[1] if not (a[1].isascii() and a[1].isdigit()) else '지문'+a[1])]=(a[2],a[3] if len(a)>3 else '')
c={'일치':0,'다름':0,'모름':0}
for k,(o,t) in off.items():
    if k not in mine: print('빠짐',k,o,t[:60]);continue
    v=mine[k][0]
    j='모름' if v=='모름' else ('일치' if (v[0]==o[0] or v[0] not in 'OX') else '다름')
    c[j]+=1
    if j=='다름' or v[0] not in 'OX' and j!='모름': print(j,k,v,mine[k][1],'||',o,t[:150])
for k in mine:
    if k not in off: print('공식없음',k)
print(len({k[0] for k in off}),len(off),c)
