import fitz,re,sys,json
from cropq import run
FOOT=re.compile(r'공인중개사 ?1차|-12-\d|\(12 ?- ?\d+\)')
def analyze(pdf):
    d=fitz.open(pdf); starts=[]; bounds={}; exp=1; LINES={}
    for pi,p in enumerate(d):
        W,H=p.rect.width,p.rect.height; mid=W/2
        cand=[];lines=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip()
                if not t: continue
                x0,y0,x1,y1=l['bbox']; col=0 if x0<mid else 1
                lines.append((col,y0,y1,t))
                m=re.match(r'^(\d{1,2})\s?\.',t)
                if m: cand.append((col,y0,int(m.group(1)),x0))
        LINES[pi]=lines
        foot=min([y0 for c,y0,y1,t in lines if FOOT.search(t) and y0>H*0.8] or [H*0.97])
        for col in (0,1):
            ys=[y0 for c,y0,y1,t in lines if c==col and y0<foot and not re.match(r'^제\s?\d?\s?과목',t)]
            if not ys: continue
            colx=[x for c,y,n,x in cand if c==col]
            ye=[y1 for c,y0,y1,t in lines if c==col and y0<foot and not FOOT.search(t)]
            bounds[(pi,col)]=(0 if col==0 else mid, mid if col==0 else W, min(ys)-2, max(ye)+3)
            for c,y,n,x in sorted(cand,key=lambda z:z[1]):
                if c==col and n==exp and (not colx or x<=min(colx)+6):
                    starts.append((n,pi,col,y)); exp+=1
    HDRX=re.compile(r'^제\s?\d?\s?과목|중개에\s?관련되는\s?규정|^부동산학개론$|^민법')
    def has(p,c,y0,y1):
        return any(cc==c and y0<=ya<y1 and not HDRX.search(t) and not FOOT.search(t) for cc,ya,yb,t in LINES[p])
    def cut(p,c,y0,y1):
        hs=[ya for cc,ya,yb,t in LINES[p] if cc==c and y0+5<ya<y1 and re.search(r'^제\s?\d?\s?과목',t.replace(' ',''))]
        return min(hs)-4 if hs else y1
    return starts,bounds,has,cut
if __name__=='__main__':
    r=sys.argv[1]; out=sys.argv[2]
    s,b,h,cu=analyze(f'paper1/{r}.pdf')
    print(r,'found',len(s), 'last',s[-1][0] if s else None)
    info=run(int(r),s,b,f'paper1/{r}.pdf',out,h,cu)
    json.dump(info,open(f'{out}/{r}_info.json','w'))
