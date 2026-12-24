# j5.sh 법|령 from to : 조문 범위 출력
K=/tmp/claude-0/s/364942225450/scratchpad/gb; case $1 in 법) F=$K/법조문/도시및주거환경정비법_법률.txt;; 령) F=$K/법조문/도시및주거환경정비법_시행령.txt;; 칙) F=$K/법조문/도시및주거환경정비법_시행규칙.txt;; esac
awk -v a="##### 제$2 " -v b="##### 제$3 " 'index($0,a)==1{p=1} index($0,b)==1{p=0} p' $F | grep -v '^$' | cut -c1-1600
