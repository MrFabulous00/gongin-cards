# bash 저장.sh 단원 차수 : 차수 끝난 상태 저장 + 문장 다시 뽑기
cd /tmp/claude-0/s/364942225450/scratchpad/js; F=/home/user/공인중개사/요약집/공인중개사법령및실무/$1단원.py
cp $F base/$1단원_$2.py; python3 문장뽑기.py $1; p=$(($2-1)); diff base/$1단원_$p.py $F | grep -c '^>'
B=/home/user/공인중개사/작업백업/해설검수기록/중개_요약집; cp $F $B/; mkdir -p $B/검수; cp 검수/*.md $B/검수/ 2>/dev/null; true
