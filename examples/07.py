def pay(amount):
    return amount - 1000 if amount >= 10000 else amount

for price, expected in [(9999, 9999), (10000, 9000),
                        (10001, 9001)]:
    actual = pay(price)
    assert actual == expected, (price, actual, expected)
    print(price, actual)
