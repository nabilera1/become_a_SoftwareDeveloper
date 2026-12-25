"""온도 센서로 선풍기 켜기 - 흔들리는 값 다루기                       [임베디드]

센서 값은 가만히 있어도 조금씩 흔들립니다.
최근 값의 평균을 쓰고, 켜는 온도와 끄는 온도를 다르게 정해 깜빡거림을 막습니다.
micro:bit나 아두이노로 옮기기 전에 규칙을 먼저 시험해 보는 모의실험입니다.
"""
from collections import deque

READINGS = [27.0, 27.6, 28.6, 27.7, 28.4, 27.3, 27.9, 28.9,
            28.3, 27.2, 27.8, 28.4, 28.2, 27.1, 26.4, 26.0]


def simple_rule(temp, fan):
    return temp >= 28                      # 28도를 기준으로 바로 켜고 끈다


def steady_rule(temp, fan):
    if temp >= 28.0:                       # 28.0도 이상이면 켠다
        return True
    if temp <= 27.0:                       # 27.0도 이하로 내려가야 끈다
        return False
    return fan                             # 그 사이에서는 지금 상태를 지킨다


def run(rule, window):
    recent = deque(maxlen=window)          # 최근 값 window개만 기억한다
    fan, changes, line = False, 0, ""
    for value in READINGS:
        recent.append(value)
        average = sum(recent) / len(recent)
        new = rule(average, fan)
        changes += new != fan
        fan = new
        line += "O" if fan else "."
    return line, changes


for title, rule, window in [("바로 판단", simple_rule, 1),
                            ("3개 평균", simple_rule, 3),
                            ("3개 평균 + 두 기준", steady_rule, 3)]:
    line, changes = run(rule, window)
    print(f"{line}  켜고 끈 횟수 {changes}번  ({title})")
print("\nO: 선풍기 켜짐, .: 꺼짐")
