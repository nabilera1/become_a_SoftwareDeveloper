"""카이사르 암호 풀기 - 글자 빈도로 열쇠 찾기                    [보안 · 알고리즘]

알파벳을 몇 칸씩 밀어 쓰는 아주 오래된 암호입니다.
영어에서 e가 가장 많이 쓰인다는 사실만으로 열쇠를 추측할 수 있습니다.
오늘날 비밀을 지키는 데는 쓸 수 없는, 원리를 배우기 위한 암호입니다.
"""
from collections import Counter

ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def shift(text, key):
    result = ""
    for ch in text:
        if ch in ALPHABET:
            # % 26 : z 다음에 다시 a로 돌아온다
            result += ALPHABET[(ALPHABET.index(ch) + key) % 26]
        else:
            result += ch                    # 띄어쓰기와 문장 부호는 그대로
    return result


message = "meet me at the science center before seven, the teacher needs help"
secret = shift(message, 7)
print("암호문:", secret)

counts = Counter(ch for ch in secret if ch in ALPHABET)
top, times = counts.most_common(1)[0]
print(f"가장 많은 글자: {top} ({times}번)")

key = (ALPHABET.index(top) - ALPHABET.index("e")) % 26
print(f"{top}가 원래 e였다면 열쇠는 {key}")
print("풀어 본 글:", shift(secret, -key))

print("\n짧은 글에서는 틀릴 수도 있다")
short = shift("good luck", 3)
top = Counter(ch for ch in short if ch in ALPHABET).most_common(1)[0][0]
key = (ALPHABET.index(top) - ALPHABET.index("e")) % 26
print(f"  {short} -> 열쇠 {key}로 추측 -> {shift(short, -key)}")
