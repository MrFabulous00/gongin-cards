# usage: a.sh file "제N조" [maxbytes]
awk -v b="##### $2 " 'index($0,b)==1{p=1;print;next} /^#/{p=0} p' "/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/$1.txt" | sed 's/<개정[^>]*>//;s/<신설[^>]*>//' | head -c ${3:-3500}; echo; echo ----
