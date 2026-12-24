cd /tmp/claude-0/s/364942225450/scratchpad/gb
python3 tools/lawat.py $1 $2 $3 > r2/tmp_q03/cur.txt; echo "### $1 $2 $3"; head -1 r2/tmp_q03/cur.txt
python3 - "${@:4}" <<'P'
import re,sys
t=open('r2/tmp_q03/cur.txt').read()
for a in sys.argv[1:]:
    w=1100
    m=re.search(r'^#+ '+re.escape(a)+r' ?\(.*?(?=^#)',t,re.M|re.S)
    print('\n'.join(x[:700] for x in m[0].split('\n')) if m else a+' 없음')
P
