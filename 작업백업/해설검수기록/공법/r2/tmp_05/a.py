import sys,re,glob
# a.py 파일부분 조번호... ; 조 전체 출력
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
f=J+sys.argv[1]+'.txt'
L=[x.rstrip() for x in open(f)]
for no in sys.argv[2:]:
    no,_,mx=no.partition(':'); mx=int(mx or 2500)
    for i,x in enumerate(L):
        if re.match(r'(#+\s*)?제'+no+r'(\s|\()',x):
            o=[x]
            for y in L[i+1:]:
                if re.match(r'(#+\s*)?제\d+조(의\d+)?(\s|\()',y) or y.startswith('#'): break
                if y.strip(): o.append(y.strip())
            print('\n'.join(o)[:mx]); print('--'); break
    else: print('없음',no)
