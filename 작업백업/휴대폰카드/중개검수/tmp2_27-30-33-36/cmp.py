import re,sys
D='/tmp/claude-0/s/364942225450/scratchpad/mix/j/'
r=sys.argv[1]
off={}
for l in open(D+'전체선택지.txt',encoding='utf8'):
    m=re.match(rf'{r}-(\d+)(\S*)\s*(.*?)\s*\|\s*(.*)',l)
    if m: off[(int(m[1]),m[2])]=(m[3],m[4].strip())
mine={}
for l in open(D+f'tmp2_27-30-33-36/{r}.txt',encoding='utf8'):
    if not l.strip(): continue
    k,a,s=l.rstrip('\n').split('|',2)
    m=re.match(r'(\d+)(.*)',k); mine[(int(m[1]),m[2])]=(a,s)
c={'일치':0,'다름':0,'모름':0,'형식':0}
rows=[]
for k,(a,s) in mine.items():
    o=off.get(k)
    if o is None: j='형식'
    elif a=='모름': j='모름'
    elif a==o[0]: j='일치'
    else: j='다름'
    c[j]+=1
    if j!='일치': print(j,k,a,s,'||',o)
print('--- official not matched')
for k,v in off.items():
    if k not in mine: print(k,v)
print(c,len(off))
