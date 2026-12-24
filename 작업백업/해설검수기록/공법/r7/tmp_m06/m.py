import sys
from PIL import Image
I='/home/user/공인중개사/문항이미지2/'
out=sys.argv[1]; ims=[]
for k in sys.argv[2:]:
    r,q=map(int,k.split('-')); n=q-80 if q>80 else q; b='b' if q>80 else 'a'
    ims.append(Image.open(f'{I}{r}-{b}-{n:02}.png').convert('RGB'))
w=max(i.width for i in ims); 
c=Image.new('RGB',(w,sum(i.height+14 for i in ims)),'white'); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+14
if c.height>2400: s=2400/c.height; c=c.resize((int(c.width*s),2400))
c.save(out); print(c.size)
