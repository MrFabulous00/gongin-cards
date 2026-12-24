import sys,re
D='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
N={'국':'국토의계획및이용에관한법률','개':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법','소':'빈집및소규모주택정비에관한특례법'}
K={'법':'법률','령':'시행령','칙':'시행규칙'}
for a in sys.argv[1:]:
    # 국령4조의2[:pattern]
    m=re.match(r'(.)(.)([\d의]+)(?::(.*))?$',a); n,k,no,p=m.groups()
    t=open(D+N[n]+'_'+K[k]+'.txt').read()
    parts=no.split('의'); h='제'+parts[0]+'조'+(''.join('의'+x for x in parts[1:]))
    i=t.find('##### '+h+' ')
    if i<0: print('!!없음',a); continue
    j=t.find('\n#',i+5); s=t[i:j]
    if p:
        L=[l for l in s.split('\n')[1:] if re.search(p,l)]
        s=s.split('\n')[0]+'\n'+'\n'.join(L)
    print('['+a+']',s[:3500]); print()
