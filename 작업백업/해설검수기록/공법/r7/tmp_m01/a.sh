# a.sh 파일 '제N조' [줄수]
f=/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/$1.txt
awk -v p="##### $2 " -v p2="##### $2(" -v m=${3:-40} 'index($0,"##### ")==1{on=(index($0,p)==1||index($0,p2)==1)} on&&n<m{print;n++}' $f | cut -c1-${4:-600}
