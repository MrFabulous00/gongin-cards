"""휴대폰 카드 자료 만들기: python3 만들기.py 과목 단원 코드 → site/cards/코드.json"""
import sys,re,json,os
from bs4 import BeautifulSoup as BS
H=os.path.dirname(os.path.abspath(__file__)); Y=H+'/../요약집'; sub,un,code=sys.argv[1:4]; part=sys.argv[4] if len(sys.argv)>4 else ''   # part=나누어 쓰는 파일 이름(예: 12가). 그 파일에 있는 카드만 만든다
sys.path[:0]=[H,Y]; g={'__name__':'u'}; exec(open(f'{Y}/{sub}/{un}단원.py').read(),g); m={}; exec(open(f'{H}/{sub}/{part or un}.py').read(),m)
cfg=json.load(open(Y+'/색상설정.json')); st=cfg['단계']; mins=cfg['과목별기준'].get(sub) or [s['min'] for s in st]
def grade(n): return next(i for i,x in enumerate(mins) if n>=x)
def inner(e): return ''.join(str(x) for x in e.contents).strip()
# 두 칸이 나란한 두 묶음인 표(장점/단점 등). 첫 머리말로 고른다. 나머지 여러 줄 c2 표는 '왼쪽 말 → 오른쪽 설명' 꼴이다.
TWO={'유량(기간)','직접개입(정부가 선수로 뛴다)','지금 없는 제도','장점','영업경비에 넣는다','가지고 있는 동안(해마다)','금융기관의 위험을 줄인다','긍정적 요인',
 '형성권','제103조 위반이라 무효','무효인 것','관습법상 물권으로 인정된다','추정된다','자주점유로 본다','시효취득할 수 있다','보호된다 O','해제할 수 없다(착수했다)','행사할 수 있다','불리하게 바꾸면 무효인 것','기준액을 넘어도 적용된다','임대인이 하면 안 되는 일','확정적 유효','이 법이 적용된다',
 '중개대상물이다','수수료를 낸다','신청인이 내는 것','모든 표시·광고','권리이전용(매도·임대 등)','모든 중개에서 설명할 사항(시행령 제21조 제1항)','포상금 대상이다(제46조 제1항)','1년 이하 징역 또는 1천만원 이하 벌금','신고한다','관계 행정기관에 요청할 수 있는 자료','허가가 필요하다','일부를 임대해도 된다','관리하는 정보(시행령 제19조)',
 '광역도시계획에 담는 정책 방향(제12조, 시행령 제9조)','둘 이상의 시·군 등에 걸쳐 있는 시설','도시·군관리계획에 들어가는 것(제2조 제4호)','반드시 넣는 것','개발행위허가의 기준','개발행위 심의를 거치지 않는 경우','성장관리계획구역으로 지정할 수 있는 곳','성장관리계획에 넣는 사항(필요한 것만)','설치비용을 부과하지 않는 건축물의 예','타인의 토지에 출입할 수 있는 이유','지정한 뒤에 넣을 수 있는 네 가지','허가를 받아야 하는 행위(시행령 제16조)','도시개발조합의 임원이 될 수 없는 사람(제14조 제3항)','대의원회가 대신할 수 없는 총회 의결사항','환지계획에 넣는 것','도시개발채권을 사야 하는 사람','특수구조 건축물의 기준','사전결정으로 의제되는 것','도시·군계획시설 등의 가설건축물을 허가하지 않을 수 있는 사유','공개공지의 규칙','결합건축을 할 수 있는 지역·구역','조정·재정의 대상이 되는 분쟁(제88조)','부대시설(제2조 제13호, 시행령 제6조)','농취증이 필요 없는 취득',
 '표준세율 − 2% (제15조 제1항)',
 '지적도·임야도에 있다','복구자료이다','합병할 수 없다',
 '없어진다(국세 제26조, 지방세 제37조)','당해세다',
 '대가가 있어 양도다(과세)',
 '위원회가 심의·의결한다','확정공고에 넣는 것','등기촉탁을 한다'}
PAIR={'판례가 독립된 물건으로 보는 것','지금 바뀌는 중인 땅','핵이 여러 개 생기는 까닭','정부개입의 근거(이유)','시장가치의 뜻에 나오는 말','시장가치 외의 가치를 쓸 수 있는 경우','문제에 나온 말',
 '동기의 착오로 취소할 수 있는 경우','경우','상대방 丙이','물음','丙이 甲에게','법정추인 사유(제145조)','장면','무엇을','기한이익 상실특약의 종류','이런 물권은 안 된다','잘못된 등기의 명의인','무엇을 소유하려는 지상권인가','기간을 정하지 않은 전세권을 끝내는 법','주고받는 관계 (제317조, 동시이행)','항목','이런 경우는 제535조가 아니다','규칙','요건','선이행의무자도 거절할 수 있는 두 경우','권리가 있기만 해도','재판에서','동시이행 O: 넘겨주고 돈 받기','동시이행 O: 끝난 뒤 서로 돌려주기','동시이행 X','매수인이 할 수 있나','더 묻는 것','누가','상황','乙이 땅을 처분했을 때','환매권을 행사한 뒤','문제가 된 일','행동','붙인 것이','대항력 있는 임차인이 사는 집이 팔리면','연체차임','임대인이 청구하면','청구','헷갈리는 점','통지의 내용','쟁점','말소를 청구할 수 없는 때','甲이 하는 일','甲과 乙의 뒷이야기','사람',
 '보기','나무','심의사항(제2조의2 제1항)','제척사유','쓴 사람과 명칭','받은 돈','장관이 명할 수 있는 개선조치(제42조의4)','위원','누가 정한 수수료를 내나','사유(제35조 제1항)','사유(제38조 제1항)','사무소와 영업에 관한 사유(제38조 제2항)','거래와 처분 이력에 관한 사유(제38조 제2항)','위반(제48조)','허가가 필요한 곳','숫자','구역','허가를 받으면','이렇게 되면','허가받은 목적','위반한 모습',
 '제안할 수 있는 것','땅의 상태','공동구관리자가 할 일','관리청이 불분명한 재산','기반시설부담구역의 건축행위','도시개발사업의 시행자 변경 사유','해산·종결을 정하는 총회(제14조의2)','등록하지 않아도 되는 자','승인을 취소할 수 있는 사유(제16조 제4항)','동의를 받으면 전매할 수 있는 경우(시행령 제73조 제4항)','공공택지 외, 분양가격이 시세의 80% 이상 100% 미만',
 '6월 1일과 매매','합산배제 신고한 집은 1세대 1주택을 셀 때','재산세가 이렇게 부과되었으면','연령(6월 1일 현재)','종부세 납부할 세액',
 '재산세에서 주거와 다른 용도를 함께 쓰는 건물','6월 1일 현재의 상황','국가 등과 관련된 재산세 비과세','쓰임새에 따른 재산세 비과세',
 '정하는 원칙(시행령 제59조)','잡종지(시행령 제58조 제28호)',
 '취득세 과세대상(제7조 제1항)','경우(시행령 제11조)','배우자·직계존비속에게서 취득','시가표준액의 대상','주택 수에 더하는 것','중과 대상','취득세를 매기지 않는 경우','위반','80% 중가산세를 쓰지 않는 것','누가 알리나',
 '등기할 수 있나','등기가 실제와 다른 부분','등기관이 잘못을 찾았을 때(제32조)','용어(제2조)','칸','등기기록의 폐쇄(제20조)','경우(규칙 제34조~제40조)','공동으로 신청하는 등기(판결이 없을 때)','판결','함께 묻는 것','등기명의인이 될 수 있나','등기명의인이 될 수 없는 것','법이 따로 정한 대위','대리인','촉탁하는 등기','권리자',
 '법인 아닌 사단·재단이 신청할 때(규칙 제48조)','등기원인','농지의 소유권을 얻는 원인(등기예규)','허가','전자신청의 사용자등록(규칙 제68조·제69조)','종이 신청서를 쓰는 법(규칙 제56조·제57조)','기한','「부동산등기 특별조치법」의 60일(제2조)','호','‘사건이 등기할 것이 아닌 경우’(2호, 규칙 제52조)','각하할 사유가 아닌 것','등기필정보를 작성·통지하지 않는 경우(제50조, 규칙 제109조)','다음 등기를 신청할 때','없을 때의 방법','무엇에 대한 이의인가','받은 기록명령','취득이 원인이어도 등록면허세를 내는 등기·등록(제23조)','세 배로 매기는 대도시 등기(제28조 제2항)','경우(제25조)','등록면허세 비과세(제26조)','경우(제30조)','신고나 납부를 어떻게 했나'}
def table(t):
    rows=[[inner(c) for c in r.find_all(['th','td'],recursive=False)] for r in t.find_all('tr')]; h,b=[re.sub(r'<br/?>',' ',x) for x in rows[0]],rows[1:]
    if len(h)==4 and (h[:2]==h[2:] or re.sub('<.*?>','',h[0])==re.sub('<.*?>','',h[2])): h,b=h[:2],[r[:2] for r in b]+[r[2:] for r in b if len(r)>2 and r[2]]   # 같은 머리말이 두 번 나란한 네 칸 표는 두 칸으로 편다
    c2='c2' in t.get('class',[]); hd=re.sub('<.*?>','',h[0])
    if c2 and len(b)>1 and hd not in TWO|PAIR: print('표 모양 정하기:',h)
    if hd in TWO and len(h)==2 and not h[1]: return f'<div class="tb two"><section><h4>{h[0]}</h4>'+''.join(f'<p>{x}</p>' for r in b for x in r if x)+'</section></div>'
    if (c2 and len(b)==1) or hd in TWO: return '<div class="tb two">'+''.join(f'<section><h4>{h[i]}</h4>'+''.join(f'<p>{r[i]}</p>' for r in b if r[i])+'</section>' for i in range(len(h)))+'</div>'
    if len(h)==2: return f'<div class="tb"><p class="hd">{h[0]}{' / '+h[1] if h[1] else ''}</p>'+''.join(f'<section><h4>{r[0]}</h4><p>{r[1]}</p></section>' for r in b)+'</div>'
    return '<div class="tb">'+(f'<p class="hd">{h[0]}</p>' if h[0] else '')+''.join(f'<section><h4>{r[0]}</h4>'+''.join(f'<p><i>{h[i]}</i> {r[i]}</p>' for i in range(1,len(h)) if r[i])+'</section>' for r in b)+'</div>'
cards=[]; tops=[]; use=set()
for t in g['TOPICS']:
    tops.append(dict(no=t[0],t=t[1],d=t[2]))
    for c in t[3]:
        k=c['t']
        if part and k not in m['C']: continue
        e=m['C'][k]; use.add(k); s=BS(c['body'],'html.parser'); traps=[]; memo=''; more=[]; fm=[]; calc=[]; svg=0
        for x in s.find_all(recursive=False):
            cl=x.get('class') or []
            if 'trap' in cl: traps+=[inner(li) for li in x.find_all('li')]
            elif 'memo' in cl: x.b.extract(); memo=inner(x)
            elif 'ex' in cl: pass
            elif x.name=='svg': svg+=1
            elif 'fm' in cl: fm.append(inner(x))
            elif 'calc' in cl:
                x.b.extract(); ca=x.find(class_='ca').extract(); ol=x.ol.extract()
                calc.append([inner(x),[inner(li) for li in ol.find_all('li',recursive=False)],re.sub(r'^답 ','',inner(ca))])
            elif x.name=='table': more.append(table(x))
            elif x.find('svg'): svg+=1; print('그림이 든 상자를 뺌:',k,'|',''.join(q for q in x.find_all(string=True) if not q.find_parent('svg')))
            else: more.append(str(x))
        for i,v in e.get('trap',{}).items(): traps[i:i+1]=[v]   # 번호가 개수와 같으면 맨 뒤에 더한다
        for i,(x,y) in e.get('calc',{}).items(): assert calc[i][0].count(x)==1; calc[i][0]=calc[i][0].replace(x,y)   # 계산 문제의 가리키는 말만 바꾼다
        fm=[re.sub(r'(\([^()]*\)|\S+)<sup>(.*?)</sup>',r'<span style="white-space:nowrap">\1<sup>\2</sup></span>',f) for f in fm]
        if svg and not e.get('pic'): print('그림 없음:',k)
        n=len(c['refs'].split()); cards.append(dict(id=f'{code}-{len(cards)+1:02}',no=t[0],tt=t[1],fm=fm,calc=calc,t=k,g=grade(n),n=n,refs=c['refs'],one=c['one'],easy=e['easy'],pic=e.get('pic',''),memo=memo,trap=traps,ox=[list(o) for o in e['ox']],more=''.join(more).replace('앞 그림의','앞 카드 그림의').replace('둘째 칸은 공시하고','‘공시·이의신청’은 공시하고')))
assert use==set(m['C']) and (part or set(m['SUM'])=={x['no'] for x in tops}),set(m['C'])-use
ids={c['t']:c['id'] for c in cards}
out=dict(code=code,subject=sub,unit=un,name=g['NAME'],lead=g['LEAD'],topics=tops,cards=cards,sum={k:[[a,b,ids[c]] for a,b,c in v] for k,v in m['SUM'].items()})
def put(o,f):   # 여럿이 한꺼번에 만들어도 깨지지 않게 다 쓴 뒤 바꿔 놓는다
    p=f'{H}/site/cards/{f}.json'; q=f'{p}.{os.getpid()}'; json.dump(o,open(q,'w'),ensure_ascii=False,indent=0); os.replace(q,p)
put(out,code); print(len(cards),'장',[sum(c['g']==i for c in cards) for i in range(4)],os.path.getsize(f'{H}/site/cards/{code}.json'),'함정 최대',max(len(c['trap']) for c in cards))

import glob
ORD=['부동산학개론','민법','공인중개사법령및실무','부동산공법','부동산공시법및세법']; ix=[]
for f in glob.glob(f'{H}/site/cards/*.json'):
    if not re.search(r'/[a-z]\d+\.json$',f): continue
    d=json.load(open(f)); ix.append(dict(code=d['code'],subject=d['subject'],unit=d['unit'],name=d['name'],t=[c['t'] for c in d['cards']],g=[c['g'] for c in d['cards']]))
ix.sort(key=lambda d:(ORD.index(d['subject']),int(d['unit']))); put(ix,'index')
