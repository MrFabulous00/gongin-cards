import sys,re,glob
J='/tmp/claude-0/s/364942225450/scratchpad/gb/'
N={'국':'국토의계획및이용에관한법률','개':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','령':'시행령','칙':'시행규칙'}
# args: 국령84:regex
for a in sys.argv[1:]:
    m=re.match(r'(.)(.)([\d의]+)(?::(.*))?$',a,re.S)
    f=J+'법조문/'+N[m[1]]+'_'+K[m[2]]+'.txt'
    n=m[3].split('의'); h='제'+n[0]+'조'+(('의'+n[1]) if len(n)>1 else '')
    L=open(f).read().split('\n'); on=False; print('==',a,h)
    for l in L:
        if l.startswith('#'):
            on=bool(re.match(r'#+ '+h+r'( |\(|$)',l))
        if on and l.strip() and (not m[4] or l.startswith('#') or re.search(m[4],l)): print(re.sub(r'<(개정|신설)[^>]*>','',l)[:600])
