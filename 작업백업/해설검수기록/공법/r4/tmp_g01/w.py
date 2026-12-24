import sys,re,subprocess
# law kind date art regex(optional) max
law,kind,date,art=sys.argv[1:5]; k=sys.argv[5] if len(sys.argv)>5 else ''; M=int(sys.argv[6]) if len(sys.argv)>6 else 1500
o=subprocess.run(['python3','/tmp/claude-0/s/364942225450/scratchpad/gb/tools/lawat.py',law,kind,date,art+' ','60'],capture_output=True,text=True).stdout
L=o.split('\n'); print('◆',L[0][:90]); on=False; r=[]
for l in L[1:]:
    if re.match(r'#+ 제',l): 
        if on: break
        on=bool(re.match(r'#+ '+art+r'(?!의)[ (]',l))
    if on and (not k or re.search(k,l) or l.startswith('#')): r.append(l)
print('\n'.join(r)[:M])
