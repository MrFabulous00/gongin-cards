import fitz,sys,json,subprocess,re
r=sys.argv[1]; d=fitz.open(f'paper1/{r}.pdf'); S=json.load(open(f'gapseg_{r}.json'))
out=[]
for i,(p,c,y0,y1) in enumerate(S):
    pg=d[p]; W=pg.rect.width
    x0=0 if c==0 else W/2
    fn=f'scan/seg_{r}_{i}.png'
    pg.get_pixmap(dpi=300,clip=fitz.Rect(x0+4,y0-3,x0+W/2-4,min(y0+16,y1+3)),colorspace=fitz.csGRAY).save(fn)
    t=subprocess.run(['tesseract',fn,'-','-l','kor+eng','--psm','7'],capture_output=True,text=True).stdout.strip()
    out.append((p,c,round(y0),round(y1),t[:30]))
    print(i,p,c,round(y0),round(y1),t[:40])
json.dump(out,open(f'segnum_{r}.json','w'),ensure_ascii=False)
