s=open('m06.txt',encoding='utf8').read()
n=0;cur='';o='tmp_m06/'
for l in s.split('\n'):
    if len((cur+l).encode())>29000:
        open(o+'p%02d.txt'%n,'w').write(cur);n+=1;cur=''
    cur+=l+'\n'
open(o+'p%02d.txt'%n,'w').write(cur);print(n+1)
