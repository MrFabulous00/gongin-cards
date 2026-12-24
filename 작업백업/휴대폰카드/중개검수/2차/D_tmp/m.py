import sys,os
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__)); I='/home/user/공인중개사/문항이미지2/'
ids=open(os.path.dirname(B)+'/D_문항.txt').read().split()
print(len(ids))
ims=[(i,Image.open(I+i.replace('-','-a-')+'.png').convert('RGB')) for i in ids]
print([(i,m.size) for i,m in ims][:12])
# columns: width 800 each, 2 cols, max height 1500
W=780;H=1560
pages=[];cols=[];cur=[];h=0
for i,m in ims:
    m=m.resize((W,int(m.height*W/m.width)))
    if h+m.height+10>H and cur: cols.append(cur);cur=[];h=0
    cur.append((i,m));h+=m.height+10
cols.append(cur)
for p in range(0,len(cols),2):
    c=Image.new('RGB',(W*2+20,H),'white')
    n=[]
    for k,col in enumerate(cols[p:p+2]):
        y=0
        for i,m in col: c.paste(m,(k*(W+20),y));y+=m.height+10;n.append(i)
    c.save(f'{B}/p{p//2:02}.png');print(p//2,n)
