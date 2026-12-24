#!/bin/bash
# a.sh file 조...
f=/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/$1.txt; shift
for a in "$@"; do awk -v a="$a" '/^#+ /{p=0} $0 ~ ("^#+ *제"a" *[(]"){p=1} p' $f; done
