"""동아리 신청 관리 - 규칙과 저장을 한곳에 모으기                 [백엔드]

01단원의 join 함수를 '클래스'로 키웠습니다.
서버가 꺼졌다 켜져도 명단이 남도록 JSON 문자열로 저장하고 다시 불러옵니다.
"""
import json


class Club:
    def __init__(self, name, limit, members=None):
        self.name = name
        self.limit = limit                 # 정원
        self.members = members or []       # 신청한 학생 번호(가상)

    def join(self, student):
        """신청 규칙: 중복을 먼저 확인하고, 그다음 정원을 확인한다"""
        if student in self.members:
            return "이미 신청"
        if len(self.members) >= self.limit:
            return "마감"
        self.members.append(student)
        return "접수"

    def cancel(self, student):
        if student not in self.members:
            return "신청 기록 없음"
        self.members.remove(student)
        return "취소"

    def to_json(self):
        """객체 → 문자열. 파일이나 데이터베이스에 넣을 수 있는 모양으로 바꾼다"""
        return json.dumps(self.__dict__, ensure_ascii=False)

    @classmethod
    def from_json(cls, text):
        """문자열 → 객체. 저장해 둔 명단으로 다시 시작한다"""
        return cls(**json.loads(text))


club = Club("로봇반", limit=2)
for action, student in [("신청", "S01"), ("신청", "S01"), ("신청", "S02"),
                        ("신청", "S03"), ("취소", "S01"), ("신청", "S03")]:
    result = club.join(student) if action == "신청" else club.cancel(student)
    print(f"{action} {student} -> {result:<6} 현재 {len(club.members)}/{club.limit}")

saved = club.to_json()                     # 서버를 끄기 전에 저장
print("저장한 내용:", saved)

restored = Club.from_json(saved)           # 서버를 다시 켠 뒤 불러오기
print("다시 켠 뒤 S03 신청:", restored.join("S03"))
