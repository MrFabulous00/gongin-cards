import re,sys
D='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
M={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
def art(tag):
    m,k,n=tag[0],tag[1],tag[2:]
    t=open(D+M[m]+'_'+K[k]+'.txt').read().split('\n')
    a=n.split('의'); p='제'+a[0]+'조'+('의'+a[1] if len(a)>1 else '')
    out=[];on=False
    for l in t:
        if on and re.match(r'#{1,6} ',l): break
        if not on and re.match(r'#{5,6} '+p+r'\s*\(',l): on=True
        if on: out.append(l)
    print('■',tag); print('\n'.join(x for x in out if x.strip()))
for x in sys.argv[1:]: art(x)
