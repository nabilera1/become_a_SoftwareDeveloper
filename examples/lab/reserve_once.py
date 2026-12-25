"""두 번 눌러도 예약은 한 번 - 요청 번호로 중복 막기              [백엔드 · QA]

04단원의 의사코드를 실제로 실행되는 파이썬으로 옮겼습니다.
통신이 느려 버튼을 다시 눌러도, 같은 요청 번호면 처음 결과를 그대로 돌려줍니다.
"""


class Booking:
    def __init__(self, seats):
        self.seats = seats
        self.done = {}                     # (사용자, 요청번호) -> 처음 처리한 결과

    def reserve(self, user, request_id):
        key = (user, request_id)
        if key in self.done:               # 이미 처리한 요청이면 자리를 줄이지 않는다
            return self.done[key]
        if self.seats == 0:
            return "마감"                  # 마감은 저장하지 않는다: 취소 표가 나오면 다시 시도할 수 있게
        self.seats -= 1
        self.done[key] = f"예약 완료 {len(self.done) + 1}번"
        return self.done[key]


festival = Booking(seats=2)
requests = [("A", 17, "A가 예약 버튼을 누름"),
            ("A", 17, "응답이 늦어 같은 요청을 다시 보냄"),
            ("B", 17, "B도 우연히 17번을 사용"),
            ("C", 18, "C가 늦게 도착")]

for user, number, memo in requests:
    result = festival.reserve(user, number)
    print(f"{memo:<22} | {result} | 남은 자리 {festival.seats}")

# 사람이 눈으로 확인하는 대신 코드로도 확인한다
assert festival.seats == 0
assert len(festival.done) == 2, "예약은 두 건이어야 한다"
print("검사 통과: 네 번 요청했지만 예약은 두 건")
