# a.sh 파일 '제N조' 줄수
f=$1; n=$2; k=${3:-20}
awk -v n="$n" -v k="$k" 'index($0,n"(")||index($0,n" "){ if(!d && $0 ~ "^[# ]*"n"[ (]"){d=1;c=0} } d&&c<k{print;c++}' "$f"
