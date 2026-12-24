import os as _o
_d='/home/user/공인중개사/휴대폰카드/부동산공시법및세법/'; C={}; SUM={}
for _p in '가나':
    _m={}; exec(open(_d+'11'+_p+'.py').read(),_m); C.update(_m['C']); SUM.update(_m['SUM'])
