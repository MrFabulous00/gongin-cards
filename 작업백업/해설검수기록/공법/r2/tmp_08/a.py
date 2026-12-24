import sys,re
B='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
M={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
T={'법':'법률','영':'시행령','칙':'시행규칙'}
for a in sys.argv[1:]:
    k,n=a.split(':'); f=B+M[k[0]]+'_'+T[k[1]]+'.txt'
    L=open(f,encoding='utf-8').read().split('\n')
    out=[];on=False
    for l in L:
        s=l.strip().lstrip('#').strip().strip('*')
        m=re.match(r'제(\d+)조(의\d+)?(?=[\s(（]|$)',s)
        if m and not re.match(r'제\d+조(의\d+)?(제|에|의\D|부터|및|까지)',s):
            cur=m.group(1)+(m.group(2) or '')
            if on and cur!=n: break
            if cur==n: on=True
        if on: out.append(l)
    print('=====',a); print('\n'.join(x for x in out if x.strip())[:6000])
