"""비밀번호를 안전하게 저장하기 - 원래 글자는 남기지 않는다               [보안]

회원 정보가 새어 나가도 비밀번호를 바로 알 수 없게 저장합니다.
사람마다 다른 소금(salt)을 섞고, 일부러 여러 번 계산해 하나씩 맞혀 보기 어렵게 합니다.
연습용 비밀번호만 넣어 보세요. 실제로 쓰는 비밀번호는 넣지 않습니다.
"""
import hashlib
import hmac
import os

ROUNDS = 100_000                           # 많을수록 안전하지만 로그인도 느려진다


def make_record(password, salt=None):
    """저장할 값 = 소금 + 여러 번 섞은 결과"""
    salt = salt or os.urandom(16)          # 사람마다 새로 만드는 무작위 값
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ROUNDS)
    return salt, digest


def check(password, record):
    """입력한 비밀번호를 같은 방법으로 섞어 저장한 결과와 비교한다"""
    salt, digest = record
    return hmac.compare_digest(make_record(password, salt)[1], digest)


def advice(password):
    """고칠 점을 알려 준다"""
    tips = []
    if len(password) < 12:
        tips.append("12자 이상으로 늘리기")
    if password.lower() in {"password", "qwer1234", "12345678"}:
        tips.append("많이 쓰는 비밀번호 피하기")
    return tips or ["길이와 흔한 비밀번호 검사 통과"]


a = make_record("blue-river-7-lamp")
b = make_record("blue-river-7-lamp")
print("같은 비밀번호인데 저장된 값은 같은가?", a[1] == b[1])
print("맞는 비밀번호로 로그인:", check("blue-river-7-lamp", a))
print("틀린 비밀번호로 로그인:", check("blue-river-8-lamp", a))
print()
for sample in ["qwer1234", "blue-river-7-lamp"]:
    print(f"{sample}: {', '.join(advice(sample))}")
