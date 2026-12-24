from PIL import Image
q=open('F_문항.txt').read().split()
D='/home/user/공인중개사/문항이미지2/'
print(len(q))
ims=[]
for x in q:
    a,b=x.split('-'); im=Image.open(f'{D}{a}-a-{b}.png').convert('RGB'); ims.append((x,im))
print([(x,i.size) for x,i in ims][:12])
W=760
n=0
from PIL import ImageDraw
for k in range(0,len(ims),6):
    g=[]
    for x,i in ims[k:k+6]:
        i=i.resize((W,int(i.height*W/i.width)))
        c=Image.new('RGB',(W,i.height+22),'yellow'); ImageDraw.Draw(c).text((5,5),x,fill='black'); c.paste(i,(0,22)); g.append(c)
    # 2 cols
    cols=[[],[]];h=[0,0]
    for c in g:
        j=0 if h[0]<=h[1] else 1; cols[j].append(c);h[j]+=c.height
    M=Image.new('RGB',(W*2+10,max(h)),'white')
    for j in(0,1):
        y=0
        for c in cols[j]: M.paste(c,(j*(W+10),y)); y+=c.height
    M.save(f'F_tmp/m{n:02d}.png'); print(n,M.size); n+=1
