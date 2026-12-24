#!/bin/bash
# a.sh 파일 조번호(예 37 또는 27조의2)
J=/tmp/claude-0/s/364942225450/scratchpad/gb
f=$J/법조문/$1.txt; shift
for a in "$@"; do awk -v a="$a" '/^##### 제[0-9]/{p=(index($0,"##### 제" a " ")==1 || $0=="##### 제" a)} /^## /{p=0} /^### /{p=0} p' "$f" | sed 's/<개정[^>]*>//g;s/<신설[^>]*>//g'; done
