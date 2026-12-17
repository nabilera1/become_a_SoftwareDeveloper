def cost(requests):
    extra = max(0, requests - 1000)
    return 3000 + extra * 2

for n in [0, 1000, 1001, 1500]:
    print(n, cost(n))
