import os as _o
_d=__import__('os').path.dirname(__import__('os').path.abspath(__import__('sys').argv[0]))+'/부동산공시법및세법/'; C={}; SUM={}
for _p in '가나':
    _m={}; exec(open(_d+'11'+_p+'.py').read(),_m); C.update(_m['C']); SUM.update(_m['SUM'])
