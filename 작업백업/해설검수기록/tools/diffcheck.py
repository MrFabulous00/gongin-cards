import json,sys
a=json.load(open(sys.argv[1])); b=json.load(open('/home/user/공인중개사/부동산학개론/해설데이터.json'))
K=('id','official_answer','round','q','topic','current_change','image')
print('문항',len(b),'정답·OX·번호 변화',[y['id'] for x,y in zip(a,b) if any(x.get(k)!=y.get(k) for k in K) or [(c['label'],c['ox']) for c in x['choices']]!=[(c['label'],c['ox']) for c in y['choices']]],'바뀐 문항',sum(x!=y for x,y in zip(a,b)))
