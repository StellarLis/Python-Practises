def fast_pow(x, y):
    if y == 0: return 1
    if x == 0: return 0
    res = 1
    while y > 1:
        if y % 2 != 0:
            res *= x
        y //= 2
        x *= x
    res *= x
    return res


# x   y
# 2   5
# 4   2
# 16  1

for x in range(0, 100):
    for y in range(0, 100):
        assert fast_pow(x, y) == x**y