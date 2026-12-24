# 사용: bash sumprev2.sh <단원번호>  → build/uN/ 에 html, pdf, 쪽 이미지
set -e
W=/tmp/claude-0/s/364942225450/scratchpad/build/u$1; mkdir -p $W; cd /home/user/공인중개사/요약집
python3 render_sum.py 부동산학개론 $1 $W/s.html; node ../도구/topdf.js $W/s.html $W/s.pdf; cd $W; rm -f p*.png
python3 -c "
import pymupdf
d=pymupdf.open('s.pdf');print('쪽수',len(d))
for i,p in enumerate(d): p.get_pixmap(dpi=85).save(f'p{i+1:02}.png')
"
