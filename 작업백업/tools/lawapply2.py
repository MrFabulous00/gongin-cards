import json,sys,glob,shutil
DATA,PAT,LOG=sys.argv[1:4]
import os
if not os.path.exists(DATA+'.prelaw.bak'): shutil.copy(DATA,DATA+'.prelaw.bak')
D=json.load(open(DATA)); by={d['id']:d for d in D}
ok=0;bad=[];log=[]
for f in sorted(glob.glob(PAT)):
  for x in json.load(open(f)):
    d=by[x['id']]
    for b in x.get('body_fix',[]):
      fld=b['field']; import re
      parts=re.findall(r'[a-z_]+|\[\d+\]',fld); obj=d
      for p in parts[:-1]: obj=obj[int(p[1:-1])] if p.startswith('[') else obj[p]
      k=parts[-1]; k=int(k[1:-1]) if k.startswith('[') else k
      cur=obj[k]
      if cur.count(b['old'])!=1: bad.append((x['id'],fld,cur.count(b['old']))); continue
      obj[k]=cur.replace(b['old'],b['new']); ok+=1
      log.append(f"- {x['id']} [{fld}] {b.get('reason','')[:150]}")
    lc=d['law_check']; lc['flag']=bool(x['new_flag']); lc['basis']=x['new_basis']; lc['note']=x['new_note']
    d['law_status']=x['status']
    d['current_change']=bool(x['current_change']) if 'current_change' in x else ('달라짐' in x['status'])
    if x['status'].startswith('변경 없음'): lc['flag']=False
    elif x['status'].startswith(('변경 있음','확인 불가')): lc['flag']=True
    log.append(f"- {x['id']} law_check ← {x['status']}")
json.dump(D,open(DATA,'w'),ensure_ascii=False,indent=1)
open(LOG,'a').write('\n'.join(log)+'\n')
print('body_fix 적용',ok,'실패',bad)
