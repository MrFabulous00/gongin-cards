import sys,re
d='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
M={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','령':'시행령','칙':'시행규칙'}
for a in sys.argv[1:]:
    c,n=a.split(':'); lim=1500
    if '@' in n: n,lim=n.split('@');lim=int(lim)
    t=open(d+M[c[0]]+'_'+K[c[1]]+'.txt').read()
    m=re.search(r'(?m)^#{3,6} '+re.escape(n)+r'[ (].*$',t)
    print('=====',a, 'X' if not m else '')
    if m:
        s=t[m.start():]; e=re.search(r'\n#',s[5:]); e=e.start()+5 if e else 3000
        print(s[:min(e,lim)].replace('\n\n','\n'))
