import sys,re,glob
A={'K':'국토의계획및이용에관한법률','D':'도시및주거환경정비법','G':'도시개발법','B':'건축법','J':'주택법','N':'농지법','M':'건축물관리법'}
T={'l':'법률','s':'시행령','r':'시행규칙'}
for a in sys.argv[1:]:
    f,n=a.split(':'); p=f"/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/{A[f[0]]}_{T[f[1]]}.txt"
    t=open(p).read()
    m=re.search(r'^#{3,6} 제'+re.escape(n)+r' ?\(.*?(?=^#{1,6} )',t,re.S|re.M)
    print('=====',a); print(re.sub(r'\n+','\n',m.group(0))[:4000] if m else 'NONE')
