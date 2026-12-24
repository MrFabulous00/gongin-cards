import sys,re
f,arts=sys.argv[1],sys.argv[2:]
L=open(f'/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/{f}.txt').read().split('\n')
end=next((i for i,l in enumerate(L) if re.match(r'\W*부칙',l)),len(L))
for a in arts:
    a,_,p=a.partition(':')
    for i,l in enumerate(L[:end]):
        if re.match(r'\W*'+a+r'(?!의)\b',l) or re.match(r'\W*'+a+r' ?\(',l):
            j=i+1
            while j<end and not re.match(r'\W*제\d+조',L[j]): j+=1
            t='\n'.join(L[i:j])
            if p:
                m=re.search(p+r'.*?(?=\n\s*[①-⑳]|\Z)',t,re.S); t=L[i][:60]+'\n'+(m.group(0) if m else '??')
            print(t.strip(),'\n---'); break
    else: print('??',a)
