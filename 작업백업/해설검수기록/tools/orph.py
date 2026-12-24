import sys
P=open(sys.argv[1]).read().split('\f'); r=[]
for i,p in enumerate(P):
    L=[x.strip() for x in p.split('\n') if x.strip()]
    L=[x for x in L if not x.replace(' ','').replace('/','').isdigit()]
    if L and L[-1] in('개념 잡기','선택지·보기 검토','풀이','계산 풀이','묻는 것','풀이 순서'): r.append((i+1,L[-1]))
print(len(r),r)
