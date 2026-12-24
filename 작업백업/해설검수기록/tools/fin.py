import re,json
sq=lambda s:re.sub(r'\s+','',s)
for f in('n.txt','o.txt','y.txt'):
    P=open(f).read().split('\f')[:-1]; L=[len(sq(p)) for p in P]
    print(f,len(P),'글자 적은 쪽',[(i+1,l) for i,l in enumerate(L) if l<350])
import html
H=sq(html.unescape(re.sub('<[^>]+>','',open('a.html').read())))
T=sq(open('n.txt').read())
D=json.load(open('/home/user/공인중개사/부동산학개론/해설데이터.json')); O={d['id']:d for d in json.load(open('../../kc/base0.json'))}
miss=n=0
for d in D:
    for k in('keypoint','tip','concept'):
        for s in re.split(r'(?<=다\.)\s|\n',d[k]):
            if s and s not in O[d['id']][k]:
                n+=1
                if sq(s) not in H: miss+=1; print('html에 없음',d['id'],k,s[:80])
print('바뀐 문장',n,'없음',miss)
for w in('유통·홍보','원칙하나로판단'): print(w,w in T,w in H)
