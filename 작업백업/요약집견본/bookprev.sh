set -e
cd /home/user/공인중개사/요약집; python3 책만들기.py 부동산학개론 /tmp/claude-0/s/364942225450/scratchpad/build/book
python3 - <<'P'
import pymupdf
from PIL import Image
B='/tmp/claude-0/s/364942225450/scratchpad/build/'
d=pymupdf.open(B+'book.pdf'); im=[]
for p in d:
    x=p.get_pixmap(dpi=75); im.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
w,h=im[0].size
for g in range(0,len(im),10):
    s=im[g:g+10]; o=Image.new('RGB',(w*5,h*2),'grey')
    for j,x in enumerate(s):o.paste(x,(j%5*w,j//5*h))
    o.save(B+f'bs{g//10:02}.png')
P
