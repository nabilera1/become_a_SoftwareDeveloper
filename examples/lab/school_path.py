"""학교 길 찾기 - 가장 빨리 가는 길 계산하기                [알고리즘 · 게임 · 지도]

지도 앱의 길 찾기에 쓰이는 다익스트라 알고리즘입니다.
지금까지 가장 가까운 곳부터 차례로 넓혀 갑니다. 숫자는 걸어서 걸리는 시간(초)입니다.
"""
import heapq

MAP = {
    "교문": {"운동장": 60, "본관": 90},
    "운동장": {"교문": 60, "체육관": 40, "급식실": 100},
    "본관": {"교문": 90, "급식실": 30, "도서관": 50},
    "급식실": {"운동장": 100, "본관": 30, "체육관": 45},
    "체육관": {"운동장": 40, "급식실": 45},
    "도서관": {"본관": 50},
}


def shortest(start, goal, closed=()):
    """(걸린 시간, 지나온 길)을 돌려준다. closed에 있는 곳은 지나가지 않는다"""
    waiting = [(0, start, [start])]          # 시간이 짧은 것부터 꺼내는 대기 줄
    visited = set()
    while waiting:
        time, place, path = heapq.heappop(waiting)
        if place == goal:
            return time, path
        if place in visited:
            continue
        visited.add(place)
        for next_place, cost in MAP[place].items():
            if next_place not in visited and next_place not in closed:
                heapq.heappush(waiting, (time + cost, next_place, path + [next_place]))
    return None, []                          # 갈 수 있는 길이 없다


for start, goal, closed in [("교문", "급식실", ()), ("교문", "급식실", ("본관",)),
                            ("체육관", "도서관", ()), ("체육관", "도서관", ("본관",))]:
    time, path = shortest(start, goal, closed)
    note = f" ({', '.join(closed)} 공사 중)" if closed else ""
    print(f"{start} -> {goal}{note}:", f"{time}초, {' > '.join(path)}" if path else "갈 수 없음")
