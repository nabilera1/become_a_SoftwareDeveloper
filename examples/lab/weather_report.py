"""기온 자료 분석 보고서 - 빠진 값과 이상한 값 다루기              [데이터 분석]

실제 자료에는 빈칸과 잘못 적힌 값이 섞여 있습니다.
무엇을 왜 뺐는지 기록을 남기면서 요약하는 연습입니다. (자료는 연습용 가상 값)
"""
import csv
import io
from statistics import mean, median

RAW = """날짜,기온
12-01,4.5
12-02,3.0
12-03,
12-04,-1.5
12-05,99.9
12-06,0.5
12-07,2.5
12-08,측정불가
12-09,-3.0
12-10,1.0
"""

temps, dropped = {}, []
for row in csv.DictReader(io.StringIO(RAW)):       # 실제 파일이면 open("파일.csv") 를 넣는다
    day, text = row["날짜"], row["기온"]
    try:
        value = float(text)
    except ValueError:                              # 빈칸이나 글자
        dropped.append((day, text or "빈칸", "숫자가 아님"))
        continue
    if not -40 <= value <= 45:                      # 우리나라 기온으로 보기 어려운 값
        dropped.append((day, value, "범위를 벗어남"))
        continue
    temps[day] = value

print(f"사용한 자료 {len(temps)}일, 제외한 자료 {len(dropped)}일")
for day, value, reason in dropped:
    print(f"  제외 {day}: {value} ({reason})")

values = list(temps.values())
print(f"\n평균 {mean(values):.1f}도, 중앙값 {median(values):.1f}도")
coldest = min(temps, key=temps.get)
print(f"가장 추운 날 {coldest} ({temps[coldest]}도)")

print("\n날짜별 기온 (한 칸 = 0.5도)")
for day, value in temps.items():
    bar = "#" * int(abs(value) * 2)
    print(f"  {day} {value:>5} " + (f"{bar:>8}|" if value < 0 else f"{'':>8}|{bar}"))

wrong = mean(values + [99.9])
print(f"\n99.9도를 빼지 않았다면 평균은 {wrong:.1f}도")
