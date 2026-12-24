# usage: a.sh file 조 [lines]
awk -v p="^ *#* *제$2( |\\\\()" -v n="${3:-40}" '$0~p{f=1;c=0} f&&c>0&&/^ *#* *제[0-9]+조(의[0-9]+)?( |\()/{exit} f{print;c++; if(c>n)exit}' "$1"
