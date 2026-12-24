import re,sys
f=sys.argv[1]; t=open(f,encoding='utf8').read()
parts=re.split(r'(?m)^(?=#{3,} )',t)
for a in sys.argv[2:]:
    for p in parts:
        if re.match(rf'#+ 제{a} ?[ (]',p): print(p.strip()); print('---'); break
    else: print('NONE',a)
