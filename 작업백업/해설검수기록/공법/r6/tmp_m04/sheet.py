from PIL import Image
import sys
D='/home/user/공인중개사/문항이미지2/'
Q='28-76 37-64 36-67 37-53 27-86 26-101 27-120 35-47 32-50 31-53 29-54 37-75 27-99 26-100 35-44 33-46 27-88 25-96 37-59 36-66 35-68 30-59 31-44 35-71 30-64 33-41 35-62 35-46'.split()
def p(q):
    r,n=q.split('-'); n=int(n)
    return D+(f'{r}-b-{n-80:02d}.png' if int(r)<=27 else f'{r}-a-{n}.png')
for i in range(0,len(Q),4):
    ims=[]
    for q in Q[i:i+4]:
        im=Image.open(p(q)).convert('RGB'); w=900; ims.append(im.resize((w,int(im.height*w/im.width))))
    cols=[ims[:2],ims[2:]]
    H=max(sum(x.height+15 for x in c) for c in cols)
    s=Image.new('RGB',(1820,H),'white')
    for k,c in enumerate(cols):
        y=0
        for x in c: s.paste(x,(k*915,y)); y+=x.height+15
    s.save(f's{i//4}.png'); print(i//4,Q[i:i+4],s.size)
