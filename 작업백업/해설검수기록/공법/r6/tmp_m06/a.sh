J=/tmp/claude-0/s/364942225450/scratchpad/gb
# usage a.sh file '제N조' lines
f=$(ls $J/법조문/$1); grep -n -m1 -A${3:-20} "^ *$2[ (]" "$f" | cut -c1-900
