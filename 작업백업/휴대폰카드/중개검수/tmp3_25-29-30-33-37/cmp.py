import re
D='..'
off={}
for l in open(D+'/전체선택지.txt'):
    m=re.match(r'(\d\d-\d\d)(\S+?) ([OX]) \| (.*)',l.strip()) or re.match(r'(\d\d-\d\d)(.+?) ([OX]) \| (.*)',l.strip())
    if m: off.setdefault(m[1],[]).append((m[2],m[3],m[4]))
C={'①':'1','②':'2','③':'3','④':'4','⑤':'5'}
mine={}
for r in (25,29,30,33,37):
    for l in open(f'{r}.txt'):
        l=l.rstrip('\n')
        if not l: continue
        a=l.split('|'); q=f'{r}-{a[0].zfill(2)}'; body='|'.join(a[1:-1]); ans=a[-1].strip()
        d={}
        for p in body.split(';'):
            m=re.match(r'\s*([1-5ㄱ-ㅎ]|지문\d)([OX?])(.*)',p)
            if m: d[m[1]]=(m[2],m[3].strip())
        mine[q]=(d,body,ans)
if __name__=='__main__':
    print(len(mine),sum(len([x for x in off[q] if x[0]!='→']) for q in mine))
    for q,(d,b,a) in mine.items():
        labs=[C.get(x[0],x[0]) for x in off[q] if x[0]!='→']
        o={C.get(x[0],x[0]):x[1] for x in off[q]}
        miss=[x for x in labs if x not in d]; extra=[x for x in d if x not in labs]
        diff=[(x,d[x],o[x]) for x in labs if x in d and d[x][0]!='?' and d[x][0]!=o[x]]
        if miss or extra or diff: print(q,'ans',a,'miss',miss,'extra',extra,'diff',diff, b[:150] if miss else '')
