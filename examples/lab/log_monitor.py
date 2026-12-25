"""서버 기록 살펴보기 - 언제부터 문제가 생겼을까?                [클라우드 · 보안]

서버는 요청을 받을 때마다 기록(로그)을 한 줄씩 남깁니다.
기록을 분 단위로 묶어 오류 비율을 계산하고, 기준을 넘으면 알립니다.
"""
import re
from collections import defaultdict

LOG = """\
09:00:03 GET /meals 200 35ms
09:00:21 GET /meals 200 41ms
09:00:48 GET /login 200 80ms
09:01:05 GET /meals 200 39ms
09:01:09 GET /meals 500 912ms
09:01:33 GET /login 200 77ms
09:02:02 GET /meals 500 1204ms
09:02:04 기록이 깨진 줄
09:02:15 GET /meals 500 1190ms
09:02:40 GET /login 200 85ms
"""
#            시:분      초     방식  주소    상태   걸린 시간
PATTERN = re.compile(r"(\d\d:\d\d):\d\d (\w+) (\S+) (\d{3}) (\d+)ms")
ALERT = 0.5                                # 오류 비율이 50% 이상이면 알림

minutes = defaultdict(list)
errors_by_page = defaultdict(int)
broken = 0
for line in LOG.splitlines():
    found = PATTERN.fullmatch(line)
    if not found:                          # 모양이 다른 줄도 몇 개인지 세어 둔다
        broken += 1
        continue
    minute, method, page, status, ms = found.groups()
    minutes[minute].append((int(status), int(ms)))
    if status.startswith("5"):             # 5로 시작하면 서버 쪽 오류
        errors_by_page[page] += 1

print("시각   요청 오류율  가장 느린 응답")
for minute, items in minutes.items():
    rate = sum(status >= 500 for status, _ in items) / len(items)
    slowest = max(ms for _, ms in items)
    mark = "  <- 알림" if rate >= ALERT else ""
    print(f"{minute} {len(items):>4} {rate:>6.0%} {slowest:>8}ms{mark}")

print("\n오류가 난 주소:", dict(errors_by_page))
print("읽지 못한 줄:", broken)
