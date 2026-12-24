import re,sys
D='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
M={'국':'국토의계획및이용에관한법률','도개':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
f=open(D+M[sys.argv[1]]+'_'+K[sys.argv[2]]+'.txt',encoding='utf-8').read()
i=f.find('\n부칙'); body=f[:i] if i>0 else f
for a in sys.argv[3:]:
    m=re.search(r'(?m)^[#\s\*]*제'+a.replace('의','조의',1)+('' if '의' in a else '조')+r'\s*[\(（].*?(?=^[#\s\*]*제\d+조(의\d+)?\s*[\(（]|\Z)',body,re.S|re.M)
    print('==',sys.argv[1],sys.argv[2],a); print(m.group(0).strip() if m else '없음')
