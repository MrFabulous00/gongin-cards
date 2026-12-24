import sys,re
sys.path.insert(0,'/home/user/공인중개사/요약집')
ns={}
exec(open('/home/user/공인중개사/요약집/민법/1단원.py').read(),ns)
own=set(re.findall(r'^######## (\d\d-\d\d)',open('/tmp/claude-0/s/364942225450/scratchpad/ms/1단원_기출해설.txt').read(),re.M))
ex={}
for t in ns['TOPICS']:
  for c in t[3]:
    r=c['refs'].split(); print(t[0],c['t'],len(r),'외부:',[x for x in r if x not in own])
    for x in r: 
      if x not in own: ex.setdefault(x,[]).append(c['t'])
print(len(own),sorted(own)); print(len(ex))
for k in sorted(ex): print(k,ex[k])
