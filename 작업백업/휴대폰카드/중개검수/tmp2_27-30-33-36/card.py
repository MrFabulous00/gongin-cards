import sys,re
f,t=sys.argv[1],sys.argv[2]
s=open(f'/home/user/공인중개사/요약집/공인중개사법령및실무/{f}단원.py',encoding='utf8').read()
parts=re.split(r"\n(?= dict\(t=)",s)
for p in parts:
    m=re.match(r" dict\(t='([^']*)'",p)
    if m and t in m[1]:
        p=re.sub(r'<svg.*?</svg>','[SVG]',p,flags=re.S)
        print(p[:int(sys.argv[3]) if len(sys.argv)>3 else 5000]); print('----')
