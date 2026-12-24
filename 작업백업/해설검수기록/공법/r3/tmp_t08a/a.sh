#!/bin/bash
# usage: a.sh 법파일 조 [cut]
cd /tmp/claude-0/s/364942225450/scratchpad/gb/법조문
awk -v k="##### 제$2 " 'index($0,k)==1{p=1;print;next} /^#/{p=0} p' "$1.txt" | cut -c1-${3:-420}
