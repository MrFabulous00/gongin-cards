import sys,re
f=sys.argv[1]; t=open(f).read()
for a in sys.argv[2:]:
    m=re.search(r'^##### 제'+a+r'[ (].*?(?=^#{1,6} |\Z)',t,re.S|re.M)
    print(m.group(0)[:3500] if m else 'X '+a)
