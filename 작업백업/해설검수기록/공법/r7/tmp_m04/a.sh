# usage: a.sh 법파일 '제N조' 줄수
cd /tmp/claude-0/s/364942225450/scratchpad/gb/법조문
echo "=== $1 $2"; grep -n -A${3:-14} "^ *#* *\**$2[ (]" "$1.txt" | cut -c1-700 | head -${4:-60}
