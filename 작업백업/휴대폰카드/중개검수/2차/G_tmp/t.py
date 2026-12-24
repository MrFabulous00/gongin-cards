from PIL import Image
D='/home/user/공인중개사/문항이미지2/'
q=open('/tmp/claude-0/s/364942225450/scratchpad/mix/j/2차/G_문항.txt').read().split()
ims=[(k,Image.open(D+k[:3]+'a-'+k[3:]+'.png').convert('RGB')) for k in q]
print([i.size for _,i in ims][:12], max(i.size[1] for _,i in ims))
W=900
cols=[[]];h=0
for k,i in ims:
    r=W/i.size[0]; i=i.resize((W,int(i.size[1]*r)))
    if h+i.size[1]>1900 and cols[-1]: cols.append([]);h=0
    cols[-1].append((k,i));h+=i.size[1]+10
n=0
for a in range(0,len(cols),2):
    c=cols[a:a+2]
    H=max(sum(i.size[1]+10 for _,i in x) for x in c)
    P=Image.new('RGB',(W*2+20,H),'white')
    for j,x in enumerate(c):
        y=0
        for k,i in x: P.paste(i,(j*(W+20),y)); y+=i.size[1]+10
    n+=1; P.save(f'/tmp/claude-0/s/364942225450/scratchpad/mix/j/2차/G_tmp/p{n:02}.png'); print(n,P.size,[[k for k,_ in x] for x in c])
