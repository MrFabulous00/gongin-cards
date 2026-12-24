cd /home/user/공인중개사/휴대폰카드; d=/tmp/claude-0/s/364942225450/scratchpad/mix/s
for u in 1 2 3 4 5 6 7 8 9 10 11; do python3 만들기.py 부동산공시법및세법 $u s$u; done
ps=""; for g in "1 2 3" "4 5" "6 7 8" "9 10 11"; do (for u in $g; do node 보기.js s$u $d/v$u > $d/b$u.log 2>&1; done)& ps="$ps $!"; done; wait $ps 2>/dev/null
grep -L "오류 \[\]" $d/b?.log $d/b1?.log; grep -h "넘침" $d/b?.log $d/b1?.log | sort | uniq -c
