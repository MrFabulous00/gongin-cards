# usage: a.sh file 조 [lines]
awk -v p="^ *제$2 ?\\\\(|^제$2 |^#* *제$2 " -v n="${3:-60}" 'f&&/^#* *제[0-9]+조(의[0-9]+)? *(\(|삭제|<|\[)/{exit} $0~p{f=1} f{print; if(++c>=n)exit}' /tmp/claude-0/s/364942225450/scratchpad/gb/법조문/$1.txt
