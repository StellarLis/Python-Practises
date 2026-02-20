def fast_mul(x, y):
    if x == 0 or y == 0: return 0
    res = 0
    while x > 1:
        if x % 2 != 0:
            res += y
        x //= 2
        y *= 2
    res += y
    return res


for x in range(0, 100):
    for y in range(0, 100):
        assert fast_mul(x, y) == x * y


for x in range(0, 100):
    for y in range(0, 100):
        if fast_mul(x, y) != x * y:
            print("Ошибка во время тестирования!")
            print("Ожидаемый результат: ", x * y)
            print("Текущий результат: ", fast_mul(x, y))
            exit(1)