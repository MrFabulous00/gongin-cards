import sys,re,glob
A={'도정':'도시및주거환경정비법','국토':'국토의계획및이용에관한법률','개발':'도시개발법','건축':'건축법','주택':'주택법','농지':'농지법'}
K={'법':'법률','령':'시행령','칙':'시행규칙'}
B='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
for a in sys.argv[1:]:
    f,art,*rest=a.split(':'); lim=int(rest[0]) if rest else 1500
    pat=rest[1] if len(rest)>1 else None
    s=open(B+A[f[:-1]]+'_'+K[f[-1]]+'.txt').read()
    m=re.search(r'^#+ 제'+art.replace('의','조의')+(''if '의' in art else '조')+r'[ (].*?(?=^#+ )',s,re.M|re.S)
    print('=====',a)
    if not m: print('NONE');continue
    t=re.sub(r'\n+','\n',m.group(0)); t=re.sub(r' ?<(개정|신설|본조신설|제목개정)[^>]*>','',t)
    if pat: t='\n'.join(l for l in t.split('\n') if re.search(pat,l))
    print(t[:lim])
