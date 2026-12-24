import json
ev="공인중개사법 시행령 제29조 제3항(2023.11.16 시행): 국토교통부장관과 다른 시·도지사에게 통보해야 한다"
f=[{"id":"25-20","field":"keypoint","old":"국토부장관 보고는","new":"국토부장관 보고(현행은 통보)는","kind":"나","reason":"옛 문언 '보고'가 시점 표시 없이 남아 있다(같은 문항 tip은 5차에서 고침).","evidence":ev},
{"id":"25-20","field":"choices.3.why","old":"5일 이내에 국토교통부장관에게 보고해야 한다.'","new":"5일 이내에 국토교통부장관에게 보고해야 한다.'(출제 당시 문언. 현행은 '통보')","kind":"나","reason":"'바른 문장'이 옛 문언인데 시점 표시가 없다.","evidence":ev}]
json.dump(f,open("r6/v02_고침.json","w"),ensure_ascii=False,indent=1)
