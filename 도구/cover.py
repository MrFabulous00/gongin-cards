import json,fitz,re
FOOT=re.compile(r'공인중개사 ?1차|-12-\d|\(12 ?- ?\d+\)')
HDRX=re.compile(r'^제\s?\d?\s?과목|중개에\s?관련되는\s?규정|^이 문제지')
bad=0
for r in range(25,38):
    info=json.load(open(f'qimg/{r}_info.json'))
    segs=[(p,x0,y0,y1,q) for q,v in info.items() for p,x0,y0,y1 in v['segs']]
    def covered(p,col,ya,yb):
        return [q for pp,x0,y0,y1,q in segs if pp==p and (x0>0)==(col==1) and ya>=y0-2 and yb<=y1+2]
    miss=[];multi=[]
    if r<=35:
        d=fitz.open(f'paper1/{r}.pdf')
        for pi,p in enumerate(d):
            W=p.rect.width
            for b in p.get_text('dict')['blocks']:
                for l in b.get('lines',[]):
                    t=''.join(s['text'] for s in l['spans']).strip()
                    if not t or FOOT.search(t) or HDRX.search(t.replace(' ','')) or HDRX.search(t): continue
                    x0,y0,x1,y1=l['bbox']; col=0 if x0<W/2 else 1
                    c=covered(pi,col,y0,y1)
                    if not c: miss.append((pi,col,round(y0),t[:30]))
                    elif len(c)>1: multi.append((pi,round(y0),c,t[:20]))
    else:
        S=json.load(open(f'segnum_{r}.json'))
        for i,(p,col,y0,y1,t) in enumerate(S):
            c=covered(p,col,y0,y1)
            if not c and not (i==0 or t.startswith('|')): miss.append((p,col,y0,t[:30]))
    print(r,'uncovered',len(miss),miss[:6],'overlap',len(multi),multi[:3])
