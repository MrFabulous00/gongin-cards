import subprocess,re
exec(open('/tmp/claude-0/s/364942225450/scratchpad/gb/r2/tmp_12/d.py').read().split("for b,a in need")[0])
import os
os.chdir('/tmp/claude-0/s/364942225450/scratchpad/gb/법조문')
nz=lambda s:re.sub(r'\s|<[^>]*>|\*|\\','',s)
for b,a in need.items():
    law,kind=b.rsplit('_',1)
    t=subprocess.run(['python3','../tools/lawat.py',law,kind,'2025-10-25'],capture_output=True,text=True).stdout
    open('../r2/tmp_12/'+b+'_old.txt','w').write(t)
    old=arts('../r2/tmp_12/'+b+'_old.txt'); cur=arts(b+'.txt')
    for k in a.split():
        if nz(old.get(k,''))!=nz(cur.get(k,'')):
            o=set(nz(x) for x in old.get(k,'').split('\n'))
            print(b,k)
            for x in cur.get(k,'').split('\n'):
                if nz(x) not in o: print('   +',x[:230])
