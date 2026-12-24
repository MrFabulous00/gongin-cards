import sys,re
f,arts=sys.argv[1],sys.argv[2:]
L=open('/tmp/claude-0/s/364942225450/scratchpad/jc/법조문/'+f+'.txt',encoding='utf8').read().split('\n')
for a in arts:
    n=0
    for i,l in enumerate(L):
        if re.match(r'^#* *제'+a+r' ?\(',l):
            j=i+1
            while j<len(L) and not re.match(r'^#+ ',L[j]) and j-i<45: j+=1
            print('\n'.join(L[i:j]));n+=1
            break
    if not n: print('NONE',a)
