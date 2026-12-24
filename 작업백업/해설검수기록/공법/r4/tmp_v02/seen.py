import re,sys,q
L=open('/tmp/claude-0/s/364942225450/scratchpad/gb/개정목록.md').read().split('\n')[80:186]
ids=set(m for l in L for m in re.findall(r'\b(\d\d-\d{2,3})\b',l))
