import json,sys
for a in sys.argv[1:]:
  s={'중개':'공인중개사법령및실무','공법':'부동산공법','공시세법':'부동산공시법및세법','민법':'민법','학개론':'부동산학개론'}[a.split('-')[1]]
  x=[x for x in json.load(open(f'/home/user/공인중개사/{s}/해설데이터.json')) if x['id']==a][0]
  print('=====',a,x['official_answer'],'cc',x.get('current_change'))
  for k in ('keypoint','ask','concept','tip','source_issue'): print(f'[{k}]',x.get(k))
  for i,t in enumerate(x['steps']): print(f'[s{i}]',t)
  for c in x['choices']: print('  ',c['label'],c['ox'],c['why'])
  print('[lc]',x['law_check'])
