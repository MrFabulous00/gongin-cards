# 사용법: terms_split.py <폴더> : 51~55.txt를 용어 경계에서 둘씩 나누어 51~60.txt로
import sys,os,re
d=sys.argv[1]; P=[]
for n in range(51,56):
    t=open(f'{d}/{n}.txt').read(); g=re.split(r'(?=\n==== )',t); L=sum(map(len,g)); a='';i=0
    while i<len(g) and len(a)+len(g[i])/2<L/2: a+=g[i]; i+=1
    P+=[a,''.join(g[i:])]
for i,x in enumerate(P): open(f'{d}/{51+i}.txt','w').write(x); print(51+i,x.count('\n==== '),len(x))
