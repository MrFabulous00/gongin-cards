"""휴대폰 카드 그림 틀. 단원 파일 맨 위에서 `from 카드도움 import *`."""
def FLOW(*s):
    """순서대로 묻고 답하기. FLOW(('물음이나 단계','답이나 결과'), …)"""
    return '<ol class="flow">'+''.join(f'<li><p>{q}</p><b>{a}</b></li>' for q,a in s)+'</ol>'
def TL(*p,cap=''):
    """시간 순서(위에서 아래로). TL(('때','일어난 일'), ('때','일어난 일',1), …) 셋째 칸 1이면 빨강 강조."""
    return '<figure class="tlf"><ol class="tl">'+''.join(f'<li{" class=r" if len(x)>2 and x[2] else ""}><b>{x[0]}</b><span>{x[1]}</span></li>' for x in p)+'</ol>'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
def _w(t,s=14): return sum(s*.97 if ord(c)>0x2000 else s*.6 for c in t)
def REL(label,nodes,edges,h,cap=''):
    """사람·물건 관계도. 폭 340.
    label=그림을 한 문장으로 설명(화면 읽기용). nodes={'갑':(x,y,'甲','매도인')} x,y=상자 가운데, 넷째 칸은 '' 가능(두 줄은 |).
    edges=[('갑','을','① 매매', 옵션, 밀기)] 옵션: ''파란 화살표, '-'점선, 'x'빨강, 'n'화살촉 없음, '='양쪽 화살. 글은 | 로 두 줄. 밀기=선을 옆으로 옮기는 픽셀(두 사람 사이 선이 둘일 때 ±12쯤).
    상자를 가리거나 겹치면 '관계도 확인'을 출력한다."""
    B={}; o=[]; lb=[]; bad=[]
    for k,(x,y,a,b) in nodes.items():
        bs=b.split('|') if b else []; B[k]=(x,y,max(44,_w(a)+18,*[_w(q,13)+14 for q in bs])/2,13+8.5*len(bs),a,bs)
        if x-B[k][2]<1 or x+B[k][2]>339 or y-B[k][3]<1 or y+B[k][3]>h-1: bad.append(f'{a} 상자가 그림 밖')
    K=list(B)
    for i,a in enumerate(K):
        for b in K[i+1:]:
            if abs(B[a][0]-B[b][0])<B[a][2]+B[b][2]+3 and abs(B[a][1]-B[b][1])<B[a][3]+B[b][3]+3: bad.append(f'{B[a][4]}·{B[b][4]} 상자 겹침')
    L=[]
    for e in edges:
        a,b,t=e[:3]; op=e[3] if len(e)>3 else ''; off=e[4] if len(e)>4 else 0
        x1,y1,w1,h1=B[a][:4]; x2,y2,w2,h2=B[b][:4]; dx,dy=x2-x1,y2-y1; ln=(dx*dx+dy*dy)**.5; nx,ny=-dy/ln*off,dx/ln*off
        cut=lambda w,hh: min(w/abs(dx) if dx else 9,hh/abs(dy) if dy else 9)
        s,f=cut(w1+2,h1+2),1-cut(w2+3,h2+3)
        if f-s<=.02: bad.append(f'{B[a][4]}→{B[b][4]} 선 자리가 없음')
        p=[x1+dx*s+nx,y1+dy*s+ny,x1+dx*f+nx,y1+dy*f+ny]; red='x' in op; ux,uy=dx/ln,dy/ln
        def head(x,y,ux,uy): return f'<path d="M{x:.1f} {y:.1f}L{x-9*ux-4.5*uy:.1f} {y-9*uy+4.5*ux:.1f}L{x-9*ux+4.5*uy:.1f} {y-9*uy-4.5*ux:.1f}Z" class="{"hx" if red else "ha"}"/>'
        o.append(f'<path d="M{p[0]:.1f} {p[1]:.1f}L{p[2]:.1f} {p[3]:.1f}" class="re{" x" if red else ""}{" ds" if "-" in op else ""}"/>'+('' if 'n' in op else head(p[2],p[3],ux,uy))+(head(p[0],p[1],-ux,-uy) if '=' in op else ''))
        for k in K:
            if k in(a,b): continue
            X,Y,W,H_=B[k][:4]
            if any(abs(p[0]+(p[2]-p[0])*i/40-X)<W+1 and abs(p[1]+(p[3]-p[1])*i/40-Y)<H_+1 for i in range(41)): bad.append(f'{B[a][4]}→{B[b][4]} 선이 {B[k][4]} 상자를 지남')
        if t:
            ls=t.split('|'); mx,my=(p[0]+p[2])/2,(p[1]+p[3])/2; ww=max(_w(q,13) for q in ls)+8; hh=17*len(ls); flat=abs(dy)<12
            cy=my-(hh/2+4 if off<=0 else -(hh/2+4)) if flat else my
            mx=min(max(mx,ww/2+1),339-ww/2); r=(mx-ww/2,cy-hh/2,mx+ww/2,cy+hh/2); L.append((r,t))
            lb.append(f'<rect x="{r[0]:.1f}" y="{r[1]:.1f}" width="{ww:.1f}" height="{hh}" class="lb"/>'+''.join(f'<text x="{mx:.1f}" y="{r[1]+13+17*i:.1f}" class="{"r" if red else "m"}">{q}</text>' for i,q in enumerate(ls)))
            if r[1]<0 or r[3]>h: bad.append(f'“{t}” 글이 그림 밖')
            for k in K:
                X,Y,W,H_=B[k][:4]
                if r[0]<X+W and r[2]>X-W and r[1]<Y+H_ and r[3]>Y-H_: bad.append(f'“{t}” 글이 {B[k][4]} 상자와 겹침')
    for i,(r,t) in enumerate(L):
        for q,u in L[i+1:]:
            if r[0]<q[2] and r[2]>q[0] and r[1]<q[3] and r[3]>q[1]: bad.append(f'“{t}”·“{u}” 글 겹침')
    if bad: print('관계도 확인:',label[:30],'|',' / '.join(bad))
    nd=''
    for x,y,w,hh,a,bs in B.values():
        nd+=f'<rect x="{x-w:.1f}" y="{y-hh:.1f}" width="{2*w:.1f}" height="{2*hh:.1f}" rx="5" class="nb"/><text x="{x}" y="{y+5-8.5*len(bs):.1f}">{a}</text>'+''.join(f'<text x="{x}" y="{y+22-8.5*len(bs)+17*i:.1f}" class="m">{q}</text>' for i,q in enumerate(bs))
    return f'<figure class="fg"><svg viewBox="0 0 340 {h}" role="img" aria-label="{label}">'+''.join(o+lb)+nd+'</svg>'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
