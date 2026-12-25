"""작은 Git 만들기 - 저장 시점마다 사진 찍어 두기              [개발 도구 · 백엔드]

Git은 파일 내용으로 고유 번호(해시)를 만들고, 앞 기록의 번호를 함께 적어 둡니다.
그 원리를 작은 클래스로 흉내 내 봅니다. 실제 Git은 훨씬 많은 일을 합니다.
"""
import hashlib


def make_id(text):
    """내용이 같으면 번호도 같고, 한 글자만 달라도 완전히 달라진다"""
    return hashlib.sha256(text.encode()).hexdigest()[:7]


class MiniGit:
    def __init__(self):
        self.files = {}                     # 지금 작업 중인 파일
        self.commits = {}                   # 번호 -> (메시지, 앞 번호, 파일 사진)
        self.head = None                    # 가장 최근 기록의 번호

    def commit(self, message):
        snapshot = dict(self.files)         # 복사해 두어야 나중에 바뀌지 않는다
        number = make_id(f"{self.head}{message}{sorted(snapshot.items())}")
        self.commits[number] = (message, self.head, snapshot)
        self.head = number
        return number

    def log(self):
        number = self.head
        while number:                       # 앞 번호를 따라 처음까지 거슬러 간다
            message, parent, _ = self.commits[number]
            print(f"  {number} {message}")
            number = parent

    def diff(self, old, new):
        a, b = self.commits[old][2], self.commits[new][2]
        for name in sorted(a.keys() | b.keys()):
            if a.get(name) != b.get(name):
                print(f"  {name}: {a.get(name, '(없음)')} -> {b.get(name, '(삭제)')}")

    def restore(self, number):
        self.files = dict(self.commits[number][2])


git = MiniGit()
git.files["menu.txt"] = "김밥"
first = git.commit("메뉴 처음 작성")
git.files["menu.txt"] = "김밥, 라면"
git.files["price.txt"] = "3000"
second = git.commit("라면과 가격 추가")

print("기록 보기")
git.log()
print("달라진 점")
git.diff(first, second)

git.restore(first)
print("처음으로 되돌린 파일:", git.files)
print("'김밥'과 '김밥 '의 번호:", make_id("김밥"), make_id("김밥 "))
