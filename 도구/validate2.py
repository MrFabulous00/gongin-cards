"""v2 해설(c_{r}.json, 없으면 w_{r}.json)을 검사하고 merged2.json으로 합친다.
사용: python3 validate2.py <work2/과목 폴더> <과목폴더> [prefix=c]"""
import json, sys, os
W, SUBJ = sys.argv[1], sys.argv[2]
PRE = sys.argv[3] if len(sys.argv) > 3 else 'c'
T = json.load(open(os.path.join(SUBJ, 'topics.json')))
TIDS = {t[0] for u in T['units'] for t in u['topics']}
CIRC = '①②③④⑤'
NEED = ['id', 'round', 'q', 'topic', 'official_answer', 'question_type', 'keypoint', 'ask', 'concept',
        'steps', 'choices', 'tip', 'law_check', 'source_issue']
errs, warns, out = [], [], []
for r in range(25, 38):
    src = json.load(open(f'{W}/{r}.json'))
    f = f'{W}/{PRE}_{r}.json'
    if not os.path.exists(f):
        errs.append(f'{r}: {f} 없음'); continue
    got = json.load(open(f))
    if [d['id'] for d in got] != [d['id'] for d in src]:
        errs.append(f'{r}: 문항 목록/순서 불일치'); continue
    for s, d in zip(src, got):
        i = d['id']
        for k in NEED:
            if k not in d: errs.append(f'{i}: 필드 {k} 없음')
        if d.get('official_answer') != s['official_answer']: errs.append(f'{i}: 정답 불일치')
        if d.get('topic') not in TIDS: errs.append(f'{i}: topic {d.get("topic")}')
        ch = d.get('choices') or []
        if not ch: errs.append(f'{i}: choices 비어 있음'); continue
        for c in ch:
            if str(c.get('ox', '')).upper() not in ('O', 'X'): errs.append(f'{i}: ox 값 {c.get("ox")}')
            if not c.get('why'): errs.append(f'{i}: why 비어 있음 {c.get("label")}')
        labs = [c['label'] for c in ch]
        ans = s['official_answer'].split(',')
        qt = d.get('question_type', '')
        if qt in ('옳은 것', '틀린 것') and len(ans) == 1:
            if not all(x in labs for x in CIRC): errs.append(f'{i}: ①~⑤ 중 빠진 지문 {labs}')
            want = 'O' if qt == '옳은 것' else 'X'
            for k, c in enumerate(CIRC):
                m = [x for x in ch if x['label'] == c]
                if not m: continue
                ox = m[0]['ox'].upper()
                if str(k + 1) in ans and ox != want: errs.append(f'{i}: 정답 지문 {c} ox={ox} (유형 {qt})')
                if str(k + 1) not in ans and ox == want: warns.append(f'{i}: 오답 지문 {c}도 ox={ox}')
        elif qt in ('옳은 것 모두(조합)', '틀린 것 모두(조합)', '개수', '빈칸·연결'):
            if '→' not in labs: warns.append(f'{i}: 결론 줄 없음 ({qt})')
        d['image'] = s['image']
        out.append(d)
json.dump(out, open(f'{W}/merged2.json', 'w'), ensure_ascii=False, indent=1)
print(f'문항 {len(out)} / 오류 {len(errs)} / 경고 {len(warns)}')
for e in errs[:60]: print('ERR', e)
for w in warns[:60]: print('WARN', w)
