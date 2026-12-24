from PIL import Image
import sys
from concurrent.futures import ProcessPoolExecutor as E
R='/home/user/공인중개사/'; X='/tmp/claude-0/s/364942225450/scratchpad/mix/'
def f(a):
    d,r=a; import os; os.makedirs(f'{X}{d}/시험지',exist_ok=True)
    qs=list(range(81,121)) if d=='g' and r<28 else list(range(41,81)) if (d=='g')==(r>=28) else list(range(1,41))
    ims=[(q,Image.open(R+(f'문항이미지2/{r}-b-{q-80:02}.png' if q>80 else f'문항이미지2/{r}-a-{q:02}.png' if q>40 else f'문항이미지2/{r}-b-{q:02}.png')).convert('RGB')) for q in qs]
    sheets=[];cur=[]
    cols=[[]];
    for q,i in ims:
        if sum(x.height+16 for _,x in cols[-1])+i.height>1500 and cols[-1]: cols.append([])
        cols[-1].append((q,i))
    for k in range(0,len(cols),2):
        cc=cols[k:k+2]; H=max(sum(x.height+16 for _,x in c) for c in cc); m=Image.new('RGB',(850*len(cc),H),'white')
        for j,c in enumerate(cc):
            y=0
            for _,x in c: m.paste(x,(850*j,y)); y+=x.height+16
        m.save(f'{X}{d}/시험지/{r}회_{cc[0][0][0]:02}~{cc[-1][-1][0]:02}.png')
if __name__=='__main__':
    with E() as e: list(e.map(f,[(d,r) for d in 'gs' for r in range(25,38)]))
