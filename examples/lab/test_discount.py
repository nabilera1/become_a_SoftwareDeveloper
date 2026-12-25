"""테스트 자동화 - 코드가 약속을 지키는지 코드로 확인하기      [QA · 테스트 자동화]

07단원의 할인 규칙을 unittest로 검사합니다.
일부러 잘못 만든 함수도 같은 검사에 넣어, 테스트가 실수를 잡아내는지 봅니다.

규칙: 10,000원 이상이면 1,000원 할인, 음수는 받지 않는다.
"""
import io
import unittest


def pay(amount):
    if amount < 0:
        raise ValueError("금액은 0 이상이어야 합니다")
    return amount - 1000 if amount >= 10000 else amount


def pay_wrong(amount):
    # 실수 두 가지: >= 를 > 로 잘못 쓰고, 음수 검사를 빠뜨렸다
    return amount - 1000 if amount > 10000 else amount


def make_tests(target):
    """같은 검사를 다른 함수에도 쓸 수 있게 묶는다"""
    class PayTest(unittest.TestCase):
        def test_경계값(self):
            for amount, expected in [(9999, 9999), (10000, 9000), (10001, 9001)]:
                with self.subTest(금액=amount):
                    self.assertEqual(target(amount), expected)

        def test_0원(self):
            self.assertEqual(target(0), 0)

        def test_음수는_거절(self):
            with self.assertRaises(ValueError):
                target(-1)
    return unittest.defaultTestLoader.loadTestsFromTestCase(PayTest)


for name, function in [("올바른 함수", pay), ("실수가 있는 함수", pay_wrong)]:
    result = unittest.TextTestRunner(stream=io.StringIO()).run(make_tests(function))
    print(f"{name}: 검사 {result.testsRun}개, 실패 {len(result.failures)}건")
    for test, detail in result.failures:
        print("  -", str(test).split(" ")[0], "|", detail.strip().splitlines()[-1])
