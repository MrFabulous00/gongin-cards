from PIL import Image
import sys
q=open('/tmp/claude-0/s/364942225450/scratchpad/mix/j/2차/C_문항.txt').read().split()
print(len(q)); 
ims=[]
for x in q:
    r,n=x.split('-'); im=Image.open(f'/home/user/공인중개사/문항이미지2/{r}-a-{n}.png').convert('RGB'); ims.append((x,im))
print(sorted(set(i.size[0] for _,i in ims)), sum(i.size[1] for _,i in ims)/len(ims))
W=900
from PIL import ImageDraw
i=0;p=0
rs=[]
for x,im in ims:
    im=im.resize((W,int(im.size[1]*W/im.size[0]))) if im.size[0]!=W else im
    c=Image.new('RGB',(W,im.size[1]+24),'yellow'); ImageDraw.Draw(c).text((4,4),x,fill='black'); c.paste(im,(0,24)); rs.append(c)
# 2 columns x up to H
H=1500
pages=[];cols=[[]];h=0
for c in rs:
    if h+c.size[1]>H and cols[-1]: cols.append([]);h=0
    cols[-1].append(c);h+=c.size[1]
for k in range(0,len(cols),2):
    pg=Image.new('RGB',(2*W+10,max(sum(c.size[1] for c in col) for col in cols[k:k+2])),'white')
    for j,col in enumerate(cols[k:k+2]):
        y=0
        for c in col: pg.paste(c,(j*(W+10),y));y+=c.size[1]
    pg.save(f'/tmp/claude-0/s/364942225450/scratchpad/mix/j/2차/C_tmp/p{k//2:02d}.png')
print(len(cols))
