from PIL import Image
import sys
q=open(sys.argv[1]).read().split()
D='/home/user/공인중개사/문항이미지2/'
ims=[]
for x in q:
    a,b=x.split('-'); ims.append((x,Image.open(f'{D}{a}-a-{b}.png').convert('RGB')))
print(sorted((i.size for _,i in ims))[::12])
W=900
n=0;page=[];
def fl(p,k):
    # two columns
    h=[0,0];pos=[]
    for x,i in p:
        c=0 if h[0]<=h[1] else 1
        pos.append((c*(W+20),h[c],i));h[c]+=i.size[1]+14
    im=Image.new('RGB',(2*W+20,max(h)),'white')
    for a,b,i in pos: im.paste(i,(a,b))
    im.save(sys.argv[2]+f'/p{k:02d}.png');print(k,[x for x,_ in p],im.size)
for k in range(0,len(ims),6):
    p=[]
    for x,i in ims[k:k+6]:
        r=W/i.size[0]; p.append((x,i.resize((W,int(i.size[1]*r)))))
    fl(p,k//6)
