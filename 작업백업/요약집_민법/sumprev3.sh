# 사용: bash sumprev3.sh <과목> <단원번호>  → build/<과목>_uN/ 에 s.html, s.pdf, p01.png…
set -e
W=/tmp/claude-0/s/364942225450/scratchpad/build/$1_u$2; mkdir -p $W; cd /home/user/공인중개사/요약집
python3 render_sum.py "$1" $2 $W/s.html; node ../도구/topdf.js $W/s.html $W/s.pdf; cd $W; rm -f p[0-9]*.png
python3 -c "
import pymupdf
d=pymupdf.open('s.pdf');print('쪽수',len(d))
for i,p in enumerate(d): p.get_pixmap(dpi=85).save(f'p{i+1:02}.png')
"
