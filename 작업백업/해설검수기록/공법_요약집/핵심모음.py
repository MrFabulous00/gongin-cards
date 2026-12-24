import sys,re,html,importlib.util,os
P='/home/user/공인중개사/요약집'; sys.path.insert(0,P); os.chdir(P)
strip=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',s))).strip()
import 도움
import inspect
M0=도움.MEMO
seen=[]
def memo(*a,**k):
    r=M0(*a,**k); return '\x01M'+r+'\x01E'
out=[]
for n in range(1,9):
    src=open(f'부동산공법/{n}단원.py').read().replace('from 도움 import *','from 도움 import *\nMEMO=__memo')
    g={'__memo':memo,'__name__':'u'}; exec(compile(src,f'{n}단원','exec'),g)
    out.append(f'\n##### {n}단원 {g["NAME"]}')
    for k,v in sorted(((k,v) for k,v in g.items() if re.fullmatch(r'T\d\d',k)),):
        for c in v[3]:
            out.append(f'[{n}·{v[0]}] {strip(c["t"])}')
            out.append('  핵심: '+strip(c['one']))
            b=c['body']
            for m in re.findall('\x01M(.*?)\x01E',b,re.S): out.append('  암기: '+strip(m))
open('/tmp/claude-0/s/364942225450/scratchpad/gb/yo/핵심모음.txt','w').write('\n'.join(out))
print(len(out))
