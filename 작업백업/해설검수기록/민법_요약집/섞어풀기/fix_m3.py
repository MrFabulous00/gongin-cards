P='/home/user/공인중개사/요약집/민법/'
F=[(10,"甲에게 주장하지 못할 뿐이고, <mark>甲은 원칙으로 해지할 수 있다</mark>. 다만","<mark>甲은 원칙으로 해지할 수 있다</mark>. 그러나 임대차가 이어지는 동안에는 <mark>丙에게 차임만큼의 손해배상을 청구하지 못한다</mark>. 다만"),
(11,"<mark>선의의 제3자</mark>가 소유권을 얻으면 할 수 없다.',","<mark>선의의 제3자</mark>가 소유권을 얻으면 할 수 없다. 이때 청산하지 않고 한 본등기도 <mark>본등기를 한 날로 거슬러</mark> 유효해진다.',")]
for u,a,b in F:
    p=f'{P}{u}단원.py'; s=open(p).read(); assert s.count(a)==1,(u,a); open(p,'w').write(s.replace(a,b))
