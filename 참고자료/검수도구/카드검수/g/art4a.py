import re,sys
s=open('/tmp/claude-0/s/364942225450/scratchpad/jc/법조문/도시개발법_%s.txt'%sys.argv[1]).read()
P={re.match(r'(제\d+조(?:의\d+)?)',b)[1]:b for b in reversed(re.split(r'(?m)^##### ',s)[1:]) if re.match(r'제\d+조',b)}
for a in sys.argv[2:]: print(re.sub(r' ?<(개정|신설)[^>]*>','',P['제'+a]).strip()+'\n--')
