"""python3 글모음.py 나올파일 h1 h2 … : 카드에 보이는 글을 모두 줄로 뽑는다(검수용)."""
import json,sys,re,os
H=os.path.dirname(os.path.abspath(__file__)); st=lambda x:re.sub(r'\s+',' ',re.sub(r'</?[a-zA-Z][^>]*>',' ',x)).strip()
o=open(sys.argv[1],'w')
for c in sys.argv[2:]:
    d=json.load(open(f'{H}/site/cards/{c}.json')); print(f"\n######## {d['unit']}단원 {d['name']}",file=o)
    for x in d['cards']:
        print(f"\n== {x['id']} {x['t']} (기출 {x['refs']})\n[핵심] {st(x['one'])}",file=o)
        for k,n in(('fm','식'),('easy','쉬움')):
            for i,v in enumerate(x[k],1): print(f'[{n}{i}] {st(v)}',file=o)
        if x['pic']: print('[그림]',' / '.join(re.findall(r'aria-label="([^"]+)"',x['pic'])),st(x['pic']),file=o)
        if x['memo']: print('[암기]',st(x['memo']),file=o)
        for i,v in enumerate(x['trap']): print(f'[함정{i}]',st(v),file=o)
        for i,v in enumerate(x['ox'],1): print(f'[OX{i}] {st(v[0])} → {v[1]} | {st(v[2])} ({v[3]})',file=o)
    for k,v in d['sum'].items():
        for a,b,i in v: print(f'[한장 {k}] {a}: {st(b)}',file=o)
