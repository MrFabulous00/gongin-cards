# bash bak.sh <단원> <차수꼬리표>
S=/tmp/claude-0/s/364942225450/scratchpad/ms; F=/home/user/공인중개사/요약집/민법/$1단원.py; B=/home/user/공인중개사/작업백업/요약집_민법
cp $F $S/base/$1단원_$2.py; cp $F $B/$1단원_$2.py; mkdir -p $B/검수; cp $S/검수/* $B/검수/ 2>/dev/null
cd /tmp/claude-0/s/364942225450/scratchpad/build/민법_u$1; python3 -c "
import pymupdf
d=pymupdf.open('s.pdf')
for i,p in enumerate(d): p.get_pixmap(dpi=40).save(f'k{i+1:02}.png')
print(len(d))"; montage k[0-9][0-9].png -tile 6x -geometry +4+4 kk.png; rm k[0-9]*.png
