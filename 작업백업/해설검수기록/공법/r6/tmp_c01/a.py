import sys,re
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
for s in sys.argv[1:]:
    f,a=s.split(':')
    L=open(J+f+'.txt').read().split('\n')
    for i,l in enumerate(L):
        if re.match(r'\s*#*\s*제'+a+r'\s*[\((]',l) or re.match(r'\s*#*\s*제'+a+r' ',l):
            print('=====',f,a,i+1)
            k=i
            print(L[k][:700]);k+=1
            while k<len(L) and not re.match(r'\s*#*\s*제\d+조(의\d+)?\s*[\( ]',L[k]) and k<i+45:
                print(L[k][:600]);k+=1
            break
