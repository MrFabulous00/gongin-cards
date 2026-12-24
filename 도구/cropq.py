import fitz,re,sys,os,json,numpy as np
from PIL import Image
DPI=170
def trim(img):
    a=np.asarray(img.convert('L')).copy()
    dark=(a<160); h,w=a.shape
    # remove only long continuous vertical runs (> 3x glyph height), pixel-wise
    L=int(DPI/72*12*3)
    for x in range(w):
        col=dark[:,x]
        if col.sum()<L: continue
        d=np.diff(np.concatenate(([0],col.astype(np.int8),[0])))
        st=np.where(d==1)[0]; en=np.where(d==-1)[0]
        for s0,e0 in zip(st,en):
            if e0-s0>=L: a[s0:e0,x]=255
    hr=np.where(dark.mean(axis=1)>0.85)[0]; a[hr,:]=255
    dark=(a<160)
    inner=dark[:,15:w-15] if w>40 else dark
    rows=np.where(inner.sum(axis=1)>=2)[0]
    cols=np.where(dark[rows[0]:rows[-1]+1].sum(axis=0)>=1)[0] if len(rows) else []
    if len(rows)==0: return None
    img=Image.fromarray(a)
    return img.crop((max(cols[0]-8,0),max(rows[0]-8,0),min(cols[-1]+9,w),min(rows[-1]+9,h)))
def run(r,starts,pages_bounds,pdf,outdir,has_content=lambda p,c,y0,y1:True,cut=lambda p,c,y0,y1:y1):
    """starts: list of (q,page,col,y). pages_bounds[(page,col)]=(x0,x1,top,bottom)"""
    d=fitz.open(pdf)
    order=sorted(pages_bounds)  # (page,col)
    starts=sorted(starts,key=lambda s:s[0])
    info={}
    for i,(q,pg,col,y) in enumerate(starts):
        nxt=starts[i+1] if i+1<len(starts) else None
        segs=[]; k=order.index((pg,col)); first=True
        while k<len(order):
            p,c=order[k]; x0,x1,top,bot=pages_bounds[(p,c)]
            y0=y-3 if first else top
            if nxt and (nxt[1],nxt[2])==(p,c):
                if first or has_content(p,c,y0,nxt[3]-3): segs.append((p,x0,x1,y0,nxt[3]-3))
                break
            if first or has_content(p,c,y0,bot): segs.append((p,x0,x1,y0,bot))
            first=False; k+=1
            if nxt is None and len(segs)>=1 and k<len(order) and False: break
            if nxt is None: break
        ims=[]; used=[]
        for p,x0,x1,y0,y1 in segs:
            y1=cut(p,[k for k in pages_bounds if k[0]==p and pages_bounds[k][0]==x0][0][1],y0,y1)
            if y1-y0<5: continue
            used.append((p,x0,y0,y1))
            pix=d[p].get_pixmap(dpi=DPI,clip=fitz.Rect(x0,y0,x1,y1),colorspace=fitz.csGRAY)
            im=trim(Image.frombytes('L',(pix.width,pix.height),pix.samples))
            if im: ims.append(im)
        W=max(im.width for im in ims); H=sum(im.height for im in ims)+10*(len(ims)-1)
        out=Image.new('L',(W,H),255); yy=0
        for im in ims: out.paste(im,(0,yy)); yy+=im.height+10
        fn=f'{outdir}/{r}-{q:02d}.png'; out.save(fn,optimize=True)
        info[q]={'segments':len(ims),'w':W,'h':H,'segs':used}
    return info
