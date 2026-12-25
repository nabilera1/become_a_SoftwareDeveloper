"""과일 분류기 직접 만들기 - 가까운 이웃에게 물어보기                 [AI 개발]

라이브러리 없이 k-최근접 이웃(kNN) 알고리즘을 만듭니다.
학습용 자료와 평가용 자료를 나누고, 틀린 문제를 들여다봅니다. (자료는 연습용 가상 값)
"""
from collections import Counter
from math import dist

# (무게 g, 당도) -> 과일 이름
train = [((150, 13), "사과"), ((170, 14), "사과"), ((160, 12), "사과"), ((185, 13), "사과"),
         ((90, 10), "귤"), ((80, 11), "귤"), ((100, 10), "귤"), ((110, 12), "귤"),
         ((300, 12), "배"), ((350, 13), "배"), ((320, 11), "배"), ((280, 12), "배")]
test = [((155, 13), "사과"), ((95, 11), "귤"), ((330, 12), "배"),
        ((125, 12), "사과"), ((235, 13), "배")]


def scale(point):
    """무게(80~350)가 당도(10~14)보다 숫자가 커서 결과를 혼자 정하지 않게 0~1로 맞춘다"""
    weight, sweet = point
    return ((weight - 80) / (350 - 80), (sweet - 10) / (14 - 10))


def predict(point, k):
    """가장 가까운 k개를 찾아 많이 나온 이름을 고른다"""
    near = sorted(train, key=lambda item: dist(scale(item[0]), scale(point)))[:k]
    votes = Counter(name for _, name in near)
    return votes.most_common(1)[0][0], votes


for k in (1, 3, 5):
    correct = sum(predict(point, k)[0] == answer for point, answer in test)
    print(f"k={k}: {len(test)}개 중 {correct}개 정답 ({correct / len(test):.0%})")

print("\nk=3에서 틀린 문제 살펴보기")
for point, answer in test:
    guess, votes = predict(point, 3)
    if guess != answer:
        print(f"  무게 {point[0]}g, 당도 {point[1]} | 정답 {answer}, 예측 {guess} | 이웃 {dict(votes)}")
