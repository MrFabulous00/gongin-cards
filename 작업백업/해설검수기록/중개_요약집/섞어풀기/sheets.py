# python3 sheets.py 과목 : 바뀐 쪽만 찾아 6쪽씩 이어 붙인다
import pymupdf,sys,re
from PIL import Image
s=sys.argv[1]; X='/tmp/claude-0/s/364942225450/scratchpad/mix/'
a=pymupdf.open(X+f'old/{s}_요약집.pdf'); b=pymupdf.open(f'/home/user/공인중개사/요약집/{s}_요약집.pdf')
n=lambda d:[re.sub(r'\s+','',''.join(w[4] for w in p.get_text('words') if p.rect.height*0.06<w[1]<p.rect.height*0.93)) for p in d]
A=set(n(a)); B=n(b); ch=[i for i,t in enumerate(B) if t not in A]
print(len(a),'→',len(b),'바뀐 쪽',len(ch),[i+1 for i in ch])
low=[(i+1,round(max([w[3] for w in p.get_text('words') if w[3]<p.rect.height*0.94] or [0])/p.rect.height,2)) for i,p in enumerate(b)]
print('반도 안 찬 쪽',[x for x in low if x[1]<0.5])
# 오른쪽으로 넘친 글자
print('넘침',[i+1 for i,p in enumerate(b) if any(w[2]>p.rect.width-20 for w in p.get_text('words'))])
k=0
for j in range(0,len(ch),8):
    im=[]
    for i in ch[j:j+8]:
        p=b[i].get_pixmap(dpi=72); im.append(Image.frombytes('RGB',(p.width,p.height),p.samples))
    w,h=im[0].size; m=Image.new('RGB',(w*4,h*2),'gray')
    for q,x in enumerate(im): m.paste(x,(w*(q%4),h*(q//4)))
    m.save(X+f'sh_{s}_{k}.png'); k+=1
print('장',k)
