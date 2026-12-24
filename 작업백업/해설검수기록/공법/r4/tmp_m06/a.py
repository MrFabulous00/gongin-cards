import re,sys
D='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
w=int(sys.argv[1]);f=sys.argv[2]
t=open(D+f+'.txt',encoding='utf8').read().split('\n')
for a in sys.argv[3:]:
    art,_,pat=a.partition(':')
    p=False;out=[]
    for l in t:
        if re.match(r'^#+ ',l):
            p=re.match(r'^#+ 제'+art+r'( |\(|$)',l) is not None
        if p and l.strip(): out.append(re.sub(r' ?<(개정|신설)[^>]*>','',l)[:w])
    if pat:
        out=out[:1]+[l for l in out[1:] if re.search(pat,l)]
    print('\n'.join(out));print('--')
