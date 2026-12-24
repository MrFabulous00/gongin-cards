import sys,re
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
m={'국':'국토의계획및이용에관한법률_법률','국영':'국토의계획및이용에관한법률_시행령','국칙':'국토의계획및이용에관한법률_시행규칙','농':'농지법_법률','농영':'농지법_시행령','농칙':'농지법_시행규칙','시설':'도시ㆍ군계획시설의결정ㆍ구조및설치기준에관한규칙_국토교통부령'}
t=open(J+m.get(sys.argv[1],sys.argv[1])+'.txt').read()
P=re.split(r'(?m)^(?=#+ )',t)
for a in sys.argv[2:]:
    for p in P:
        if re.match(r'#+ 제'+a+r'조(?!의)' if '의' not in a else r'#+ 제'+a.replace('의','조의')+r'(?!\d)',p): print(p)
