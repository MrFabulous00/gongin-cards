# 단원요약 감사 지시 (부동산공시법및세법)
- 먼저 /tmp/claude-0/s/364942225450/scratchpad/work9/brief_audit_sise13.md 를 읽고 공통 규칙, 웹 확인 방법, '확인된 사실'을 그대로 따른다(문항 풀이 부분은 제외).
- 대상: /tmp/claude-0/s/364942225450/scratchpad/work9/sise13/summary.json (단원별 overview, keywords, topics.points, traps). 수험생이 시험 직전에 외우는 요약이므로 틀린 숫자 하나도 있으면 안 된다.
- 모든 문장을 읽고 현행 법령(2026년 12월)과 대조한다. 숫자, 기한, 주체, 허가·신고, 초과·이상, 필요적·임의적, 원칙·예외를 특히 본다. 기억만으로 고치지 말고 의심되는 것은 웹 원문으로 확인한다(nepla.ai 등).
- traps는 '이렇게 틀리게 낸다'는 함정 설명이므로 앞부분은 틀린 내용, 뒷부분은 바른 내용이다.
- 기출 해설과 어긋나는지는 같은 폴더의 25.json~37.json에서 필요한 부분만 검색해 확인한다.
- 출력: /tmp/claude-0/s/364942225450/scratchpad/work9/sise13/audit_summary.json 에 [{"where":"u[i].topics[j].points[k]","severity":"오류|보완|표현","problem":"근거와 출처 URL","old":"원문 일부(파일에서 한 번만 나오는 문자열)","new":"고친 문자열"}] 로 저장한다. 없으면 [].
- 다른 파일은 고치지 않는다.
