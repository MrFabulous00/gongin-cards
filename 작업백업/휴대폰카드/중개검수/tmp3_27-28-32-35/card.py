import re,sys
f,t=sys.argv[1:3]
s=open('/home/user/공인중개사/요약집/공인중개사법령및실무/'+f,encoding='utf8').read()
i=s.find("dict(t='"+t); j=s.find("dict(t='",i+5)
c=s[i:j if j>0 else i+6000]
c=re.sub(r'<[^>]+>','',c); print(c[:5500])
