P='/home/user/공인중개사/요약집/'; G='부동산공법'; S='부동산공시법및세법'
F=[(G,2,"자연공원, 농공단지 등은 <mark>따로 정한 한도</mark>","자연공원, 농공단지, 공업지역의 산업단지·준산업단지 등은 <mark>따로 정한 한도</mark>"),
(G,5,"<mark>순으로 우선하여 인수할 수 있다</mark>. 이들이 인수할 수 없으면","<mark>순으로 우선하여 인수할 수 있고</mark>, 이들이 인수할 수 없으면"),
(S,5,"저당권은 <mark>채권액과 채무자</mark>, 근저당권은 <mark>채권최고액과 채무자</mark>를 꼭 적는다.","저당권은 <mark>채권액과 채무자(성명·주소)</mark>, 근저당권은 <mark>채권최고액과 채무자(성명·주소)</mark>를 꼭 적는다."),]
for d,u,a,b in F:
    p=f'{P}{d}/{u}단원.py'; s=open(p).read(); assert s.count(a)==1,(d,u,a,s.count(a)); open(p,'w').write(s.replace(a,b))
