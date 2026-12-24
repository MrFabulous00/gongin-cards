import sys,re
# a.py 법파일 조 [조...]
f=sys.argv[1]; t=open(f'/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/{f}.txt',encoding='utf8').read().split('\n')
for a in sys.argv[2:]:
    on=False
    for l in t:
        if re.match(r'\s*#*\s*제\d+조(의\d+)?[ (]',l):
            on = re.match(r'\s*#*\s*'+a+r'[ (]',l) is not None
        if re.match(r'\s*#*\s*(부칙|부 칙)',l): on=False
        if on: print(l)
    print('---')
