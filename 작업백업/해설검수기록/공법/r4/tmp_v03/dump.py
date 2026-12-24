import json,sys
R='/home/user/공인중개사/부동산공법/';D=json.load(open(R+'해설데이터.json'));S=json.load(open(R+'단원요약.json'))
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from w(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from w(v,p+f'.{i}')
    else: yield p,o
ids=sys.argv[1:]
SK={'id','round','q','subject','image','question_type','current_change'}
for d in D:
    i=f"{d['round']}-{d['q']:02}"
    if i in ids or ('U' in ids and 0) :
        print('=====',i)
        for p,v in w(d,''):
            if p in SK or v in (None,'',[]): continue
            print(f'[{p}] {v}')
for s in S:
    if 'S'+str(s['unit']) in ids:
        print('===== S',s['unit'])
        for p,v in w(s,''): print(f'[{p}] {v}')
