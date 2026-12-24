from PIL import Image
O='/tmp/claude-0/s/364942225450/scratchpad/gb/r7/tmp_m03/'
L='33-55 29-66 26-89 32-42 28-42 35-47 29-54 36-70 27-102 26-107 29-68 37-56 26-90 27-119 27-101 29-45 37-71 35-41 29-59 35-49 27-97 25-97 31-76 34-69 31-75 34-55'.split()
D='/home/user/공인중개사/문항이미지2/'
def p(x):
    r,n=x.split('-');n=int(n)
    return D+(f'{r}-b-{n-80:02d}.png' if int(r)<28 and n>80 else f'{r}-a-{n:02d}.png' if int(r)>=28 else f'{r}-a-{n:02d}.png')
W=760
for k in range(0,len(L),4):
    im=[]
    for x in L[k:k+4]:
        i=Image.open(p(x)).convert('RGB'); i=i.resize((W,int(i.height*W/i.width)),Image.LANCZOS); im.append(i)
    while len(im)<4: im.append(Image.new('RGB',(W,10),'white'))
    h1=max(im[0].height,im[1].height); h2=max(im[2].height,im[3].height)
    c=Image.new('RGB',(2*W+20,h1+h2+20),'white')
    c.paste(im[0],(0,0));c.paste(im[1],(W+20,0));c.paste(im[2],(0,h1+20));c.paste(im[3],(W+20,h1+20))
    c.save(O+f'm{k//4}.png'); print(k//4,c.size,L[k:k+4])
