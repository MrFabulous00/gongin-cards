import sys
p='/home/user/공인중개사/휴대폰카드/만들기.py';s=open(p).read()
def add(name,L):
    global s
    L=[x for x in L if repr(x) not in s]
    i=s.index('\n'+name+'={');j=s.index('}\n',i);s=s[:j]+(',\n '+','.join(map(repr,L)) if L else '')+s[j:]
    compile(s,p,'exec');open(p,'w').write(s);print(name,len(L))
