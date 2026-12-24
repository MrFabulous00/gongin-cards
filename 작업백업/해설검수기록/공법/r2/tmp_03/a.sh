J=/tmp/claude-0/s/364942225450/scratchpad/gb
# a.sh file '정규식' 줄수
n(){ grep -n -A$3 -E "$2" $J/법조문/$1.txt | cut -c1-900 | head -$(( $3 + 1 )); echo ----; }
o(){ python3 $J/tools/lawat.py "$1" "$2" 2016-10-29 "$3" $4 | cut -c1-900; echo ----; }
