import json,sys,re
P=sys.argv[1]; D=json.load(open(P)); n=0
def fix(s,flag):
    global n
    o=s
    rep="(아래 '법령 확인' 참고)" if flag else ""
    s=s.replace("(law_check 참고)",rep).replace(" — law_check 참고)",")" if not flag else " — 아래 '법령 확인' 참고)")
    s=s.replace("현행은 law_check 참고.","현행 기준은 아래 '법령 확인' 참고." if flag else "")
    s=s.replace("(source_issue 참고)","(부록 C 참고)").replace("(law_check 참고","(아래 '법령 확인' 참고")
    s=re.sub(r'\s+\)',')',s); s=s.replace(' .','.')
    if s!=o: n+=1
    return s
def walk(o,flag):
    if isinstance(o,str): return fix(o,flag)
    if isinstance(o,list): return [walk(x,flag) for x in o]
    if isinstance(o,dict): return {k:(v if k in('law_status','id','image','law_check') else walk(v,flag)) for k,v in o.items()}
    return o
D=[walk(d,d['law_check'].get('flag')) for d in D]
json.dump(D,open(P,'w'),ensure_ascii=False,indent=1)
left=[d['id'] for d in D if re.search(r'law_check|source_issue|current_change',json.dumps({k:v for k,v in d.items() if k not in('law_status','law_check','source_issue','current_change')},ensure_ascii=False))]
print('changed',n,'left',left)
