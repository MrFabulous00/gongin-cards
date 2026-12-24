import sys
from PIL import Image
D='/home/user/공인중개사/문항이미지2/'
out=sys.argv[1]; ims=[]
for r in sys.argv[2:]:
    a,b=r.split('-'); f=D+(f'{a}-b-{int(b)-80}.png' if int(a)<=27 else f'{a}-a-{b}.png')
    im=Image.open(f).convert('RGB'); w=820; im=im.resize((w,int(im.height*w/im.width))); ims.append(im)
cols=[[],[]]; h=[0,0]
for im in ims:
    k=0 if h[0]<=h[1] else 1
    cols[k].append((im,h[k])); h[k]+=im.height+14
c=Image.new('RGB',(1660,max(h)),'#888')
for k in (0,1):
    for im,y in cols[k]: c.paste(im,(k*840,y))
c.save(out); print(c.size)
