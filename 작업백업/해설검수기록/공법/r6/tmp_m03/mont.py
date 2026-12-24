from PIL import Image
import os
D='/home/user/공인중개사/문항이미지2/'
L="25-91 25-103 25-112 25-83 25-90 25-107 26-94 26-108 26-111 26-117 27-91 27-93 27-95 27-111 27-116 28-42 28-53 28-60 28-61 28-68 29-45 29-57 29-59 29-63 29-75 30-53 30-75 31-73".split()
ims=[]
for q in L:
    a,b=map(int,q.split('-'))
    f=f'{a}-b-{b-80:02d}.png' if a<=27 and b>80 else f'{a}-a-{b:02d}.png'
    p=D+f
    if not os.path.exists(p): print('없음',q,f); continue
    im=Image.open(p).convert('RGB'); print(q,f,im.size)
    w=760; im=im.resize((w,int(im.size[1]*w/im.size[0]))); ims.append(im)
for k in range(0,len(ims),4):
    g=ims[k:k+4]; H=max(g[0].size[1]+(g[2].size[1] if len(g)>2 else 0),(g[1].size[1] if len(g)>1 else 0)+(g[3].size[1] if len(g)>3 else 0))+20
    c=Image.new('RGB',(1540,H),'white')
    for i,im in enumerate(g):
        x=(i%2)*780; y=0 if i<2 else g[i-2].size[1]+20
        c.paste(im,(x,y))
    c.save(f'r6/tmp_m03/mon{k//4}.png')
