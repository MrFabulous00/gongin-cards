from PIL import Image
import glob
P='/home/user/공인중개사/문항이미지2/25-a-%02d.png'
ims=[]
for q in range(1,41):
    im=Image.open(P%q).convert('RGB'); ims.append(im)
print([i.size for i in ims][:12])
W=900
ims=[i.resize((W,int(i.height*W/i.width))) for i in ims]
n=0;i=0
while i<40:
    cols=[[],[]];hs=[0,0]
    for c in(0,1):
        while i<40 and (not cols[c] or hs[c]+ims[i].height<1500):
            cols[c].append(ims[i]);hs[c]+=ims[i].height+15;i+=1
    s=Image.new('RGB',(2*W+20,max(hs)),'white')
    for c in(0,1):
        y=0
        for m in cols[c]: s.paste(m,(c*(W+20),y)); y+=m.height+15
    n+=1; s.save(f's{n:02}.png'); print(n,i)
