"""질문에 맞는 답 찾기 - 문장을 숫자로 바꿔 비교하기                 [AI 개발]

챗봇이 비슷한 질문을 찾는 원리를 작게 만들었습니다.
문장을 두 글자씩 잘라 세고, 두 문장이 얼마나 겹치는지 0~1 사이 숫자로 계산합니다.
"""
from collections import Counter
from math import sqrt

FAQ = {
    "도서관은 몇 시까지 열어요": "평일 오후 6시까지 엽니다.",
    "급식 메뉴는 어디에서 보나요": "학교 누리집의 급식 게시판에 있습니다.",
    "동아리 신청은 언제 하나요": "3월 둘째 주에 신청을 받습니다.",
    "와이파이 비밀번호를 알려 주세요": "정보부 선생님께 문의하세요.",
}


def pieces(text):
    """'급식 메뉴' -> {'급식': 1, '식메': 1, '메뉴': 1}"""
    text = text.replace(" ", "").replace("?", "")
    return Counter(text[i:i + 2] for i in range(len(text) - 1))


def similarity(a, b):
    """코사인 유사도: 겹치는 조각이 많을수록 1에 가깝다"""
    a, b = pieces(a), pieces(b)
    overlap = sum(a[p] * b[p] for p in a)
    size = sqrt(sum(n * n for n in a.values())) * sqrt(sum(n * n for n in b.values()))
    return overlap / size if size else 0


def answer(question, limit=0.3):
    best = max(FAQ, key=lambda q: similarity(q, question))
    score = similarity(best, question)
    if score < limit:                       # 자신이 없으면 지어내지 않고 모른다고 말한다
        return score, "잘 모르겠어요. 선생님께 여쭤보세요."
    return score, FAQ[best]


for question in ["급식 메뉴 어디서 봐요?", "도서관 몇 시까지 해요?",
                 "동아리 신청 언제예요?", "밥은 뭐 나와요?"]:
    score, reply = answer(question)
    print(f"질문: {question}\n  유사도 {score:.2f} -> {reply}")
