import fitz,sys,numpy as np,subprocess,re,json
from PIL import Image
r=sys.argv[1]; d=fitz.open(f'paper1/{r}.pdf'); DPI=150; s=DPI/72
segs=[]
for pi,p in enumerate(d):
    W,H=p.rect.width,p.rect.height
    pix=p.get_pixmap(dpi=DPI,colorspace=fitz.csGRAY)
    a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width).copy()
    a[int(H*0.965*s):,:]=255  # footer
    for c in (0,1):
        x0=int((0 if c==0 else W/2)*s)+6; x1=int((W/2 if c==0 else W)*s)-6
        sub=a[:,x0:x1].copy()
        dark=sub<150
        # remove long vertical runs (lines)
        for x in range(dark.shape[1]):
            if dark[:,x].mean()>0.3: dark[:,x]=False
        rows=dark.sum(axis=1)>1
        idx=np.where(rows)[0]
        if len(idx)==0: continue
        # blank runs
        blocks=[]; st=idx[0]; prev=idx[0]
        for y in idx[1:]:
            if y-prev>int(17*s): blocks.append((st,prev)); st=y
            prev=y
        blocks.append((st,prev))
        for b in blocks:
            segs.append((pi,c,b[0]/s,b[1]/s))
print(r,len(segs))
json.dump(segs,open(f'gapseg_{r}.json','w'))
