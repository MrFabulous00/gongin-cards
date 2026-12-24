import json,sys
D=json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json'))
for a in sys.argv[1:]:
    for d in D:
        if f"{d['round']}-{d['q']:02}"==a:
            print(a,'| KP:',d['keypoint']);print('   TIP:',d['tip'])
