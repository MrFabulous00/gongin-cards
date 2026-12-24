"""판정을 통과한 수정(old→new)을 해설데이터에 적용한다.
사용: python3 apply_fix.py <해설데이터.json> <fixes.json> <log.md>
fixes: [{"id","field","old","new",...}]  field 예: concept, steps[2], choices[1].why, choices[0].ox, law_check.note, law_check.flag, topic"""
import json, re, sys
DATA, FIX, LOG = sys.argv[1:4]
D = json.load(open(DATA)); by = {d['id']: d for d in D}
fx = json.load(open(FIX))
ok, bad, log = 0, [], []

def resolve(d, path):
    parts = re.findall(r'[a-z_]+|\[\d+\]', path)
    obj = d
    for p in parts[:-1]:
        obj = obj[int(p[1:-1])] if p.startswith('[') else obj[p]
    last = parts[-1]
    key = int(last[1:-1]) if last.startswith('[') else last
    return obj, key

for f in fx:
    d = by.get(f['id'])
    if not d: bad.append((f['id'], f['field'], 'id 없음')); continue
    try:
        obj, key = resolve(d, f['field'])
        cur = obj[key]
    except Exception as e:
        bad.append((f['id'], f['field'], f'경로 오류 {e}')); continue
    if isinstance(cur, bool) or f['field'].endswith('.flag'):
        obj[key] = f['new'] in (True, 'true', 'True'); ok += 1
    elif f['field'].endswith('.ox') or f['field'] in ('topic', 'question_type'):
        obj[key] = f['new']; ok += 1
    else:
        if f['old'] not in cur or cur.count(f['old']) != 1:
            bad.append((f['id'], f['field'], f'old 불일치({cur.count(f["old"])}회)')); continue
        obj[key] = cur.replace(f['old'], f['new']); ok += 1
    log.append(f"- {f['id']} [{f['field']}] ({f.get('severity','')}) {f.get('problem','')[:200]}")
json.dump(D, open(DATA, 'w'), ensure_ascii=False, indent=1)
open(LOG, 'a').write('\n'.join(log) + '\n')
print('적용', ok, '실패', len(bad))
for b in bad: print('FAIL', b)
