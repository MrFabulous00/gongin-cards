import sys
from PIL import Image
D='/home/user/공인중개사/문항이미지2/'
def p(q):
    a,n=q.split('-');a=int(a);n=int(n)
    return D+(f'{a}-b-{n-80:02d}.png' if a<=27 and n>80 else f'{a}-a-{n:02d}.png')
out=sys.argv[1];ims=[Image.open(p(q)).convert('RGB') for q in sys.argv[2:]]
W=900;ims=[i.resize((W,int(i.height*W/i.width))) for i in ims]
cols=2;h=[0]*cols;pos=[]
for i in ims:
    c=h.index(min(h));pos.append((c*W,h[c]));h[c]+=i.height+15
o=Image.new('RGB',(W*cols,max(h)),'white')
for i,x in zip(ims,pos):o.paste(i,x)
o.save(out);print(out,o.size)
