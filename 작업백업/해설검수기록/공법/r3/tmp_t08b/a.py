import sys,re
f=sys.argv[1]; t=open(f'/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/{f}.txt').read().split('\n')
for a in sys.argv[2:]:
    p='제'+a.replace('의','조의',1) if '의' in a else '제'+a+'조'
    on=False;n=0
    for i,l in enumerate(t):
        if re.match(r'\s*#*\s*\**'+re.escape(p)+r'(?!의)(?!\d)',l) and '(' in l[:40]+'(':
            on=True
        elif on and re.match(r'\s*#*\s*\**제\d+조(의\d+)?[ (]',l): on=False; break
        if on: print(l)
    print('--')
