# 단원 파일이 함께 쓰는 틀: 표·예시·함정·암기·공식·계산·그래프 축
def T(head,rows,cls=''): return f'<table class="t {cls}"><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
def EX(t,title='쉽게 말하면'): return f'<div class="ex"><b>{title}</b> {t}</div>'
def TRAP(*t): return '<div class="trap"><b>함정</b><ul>'+''.join(f'<li>{x}</li>' for x in t)+'</ul></div>'
def MEMO(t): return f'<div class="memo"><b>암기</b> {t}</div>'
def FM(t): return f'<div class="fm">{t}</div>'
def CALC(q,steps,a): return f'<div class="calc"><b class="cl">계산 연습</b> {q}<ol>'+''.join(f'<li>{s}</li>' for s in steps)+f'</ol><div class="ca">답 {a}</div></div>'
def P(*t): return ''.join(f'<p>{x}</p>' for x in t)
U='<b class="up">→ 오른쪽</b>'; L='<b class="dn">← 왼쪽</b>'
up='<b class="up">▲</b>'; dn='<b class="dn">▼</b>'

# ---------- 그래프 ----------
def ax(x,y,w=150,h=120,xl='수량',yl='가격'):
    return f'<path d="M{x} {y-h} V{y} H{x+w}" class="ax"/><text x="{x-4}" y="{y-h-5}" class="s">{yl}</text><text x="{x+w-4}" y="{y+14}" class="s" text-anchor="end">{xl}</text>'
MK='<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="#c62828"/></marker></defs>'

# ---------- 사람 관계도(REL)와 시간표(TL): 법 과목용 ----------
def _w(t): return sum(10 if ord(c)>0x2000 else 5.6 for c in t)
def REL(nodes,edges,h=150,sm=False):
    """nodes={'甲':(x,y,'甲','매도인')} x,y=상자 가운데(0~520), 넷째 칸은 '' 가능. edges=[(출발,도착,'글',옵션)] 옵션: ''실선, '-'점선, 'x'빨간선, 'n'화살표 없음(관계만). 글에 |를 넣으면 두 줄."""
    o=['<defs><marker id="arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="#1f5f9e"/></marker><marker id="arx" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="#c62828"/></marker></defs>']
    B={}
    for k,(x,y,a,b) in nodes.items(): B[k]=(x,y,max(46,_w(a)*1.1+16,_w(b)+14)/2,19 if b else 13)
    lb=[]
    for e in edges:
        a,b,t=e[:3]; op=e[3] if len(e)>3 else ''; off=e[4] if len(e)>4 else 0
        x1,y1,w1,h1=B[a]; x2,y2,w2,h2=B[b]; dx,dy=x2-x1,y2-y1; L=(dx*dx+dy*dy)**.5 or 1; nx,ny=-dy/L*off,dx/L*off
        def cut(w,hh): return min(w/abs(dx) if dx else 9,hh/abs(dy) if dy else 9)
        s,f=cut(w1+2,h1+2),1-cut(w2+3,h2+3)
        p=(x1+dx*s+nx,y1+dy*s+ny,x1+dx*f+nx,y1+dy*f+ny); red='x' in op
        o.append(f'<path d="M{p[0]:.1f} {p[1]:.1f} L{p[2]:.1f} {p[3]:.1f}" class="{"re x" if red else "re"}{" ds" if "-" in op else ""}"'+('' if 'n' in op else f' marker-end="url(#{"arx" if red else "arr"})"')+'/>')
        if t:
            ls=t.split('|'); mx,my=(p[0]+p[2])/2,(p[1]+p[3])/2; ww=max(map(_w,ls))+6; flat=abs(dy)<12
            y0=my-(7+13*(len(ls)-1) if (flat and off<=0) else (-14 if flat else 13*(len(ls)-1)/2-3.5))
            lb.append(f'<rect x="{mx-ww/2:.1f}" y="{y0-10:.1f}" width="{ww:.1f}" height="{13*len(ls):.1f}" fill="#fff"/>'+''.join(f'<text x="{mx:.1f}" y="{y0+13*i:.1f}" class="s" text-anchor="middle">{q}</text>' for i,q in enumerate(ls)))
    o+=lb
    for k,(x,y,a,b) in nodes.items():
        w,hh=B[k][2:]; o.append(f'<rect x="{x-w:.1f}" y="{y-hh}" width="{2*w:.1f}" height="{2*hh}" rx="3" class="nb"/><text x="{x}" y="{y-2 if b else y+4}" class="b" text-anchor="middle">{a}</text>'+(f'<text x="{x}" y="{y+12}" class="s" text-anchor="middle">{b}</text>' if b else ''))
    return f'<svg viewBox="0 0 520 {h}" class="g{" sm" if sm else ""}">'+''.join(o)+'</svg>'
def TL(pts,h=78):
    """시간 순서. pts=[('날짜나 순번','일어난 일(|로 두 줄)',강조여부)]"""
    n=len(pts); st=480/n; o=['<defs><marker id="art" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="#59636e"/></marker></defs><path d="M12 30 H508" class="ax" marker-end="url(#art)"/>']
    for i,p in enumerate(pts):
        x=20+st*(i+.5); r=len(p)>2 and p[2]
        o.append(f'<circle cx="{x:.1f}" cy="30" r="4.5" fill="{"#c62828" if r else "#1f5f9e"}"/><text x="{x:.1f}" y="18" class="s" text-anchor="middle">{p[0]}</text>'+''.join(f'<text x="{x:.1f}" y="{50+13*j}" class="{"b" if r else "s"}" text-anchor="middle">{q}</text>' for j,q in enumerate(p[1].split('|'))))
    return f'<svg viewBox="0 0 520 {h}" class="g">'+''.join(o)+'</svg>'
def NEW(t): return f'<div class="plus"><b>새 판례</b> {t}</div>'
def CHG(t): return f'<div class="plus"><b>바뀐 법</b> {t}</div>'
