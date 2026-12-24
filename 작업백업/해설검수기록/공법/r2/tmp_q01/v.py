import json,sys
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json'))}
B={f"{d['round']}-{d['q']:02}":d for d in json.load(open('/tmp/claude-0/s/364942225450/scratchpad/gb/base1.json'))}
if D!=B: print('!! differs from base1')
for i in sys.argv[1:]:
    print('#####',i); print(json.dumps(D[i],ensure_ascii=False,indent=0))
