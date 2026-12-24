import sys,re
t=open(sys.argv[1]).read(); m=re.search(r'(?m)^#+ 제'+sys.argv[2]+r'조 .*$',t); s=t[m.start():]; e=re.search(r'(?m)^#+ ',s[5:])
print(re.sub(r'\n+','\n',s[:e.start()+5] if e else s)[:int(sys.argv[3])])
