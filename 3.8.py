def mul_bites(x, y, bites):
    x &= (2 ** bites - 1)
    y &= (2 ** bites - 1)
    return x * y

def mul16k(x, y):
    x_child = x & 0xFF
    y_child = y & 0xFF
    x_parent = (x >> 8) & 0xFF
    y_parent = (y >> 8) & 0xFF

    a = mul_bites(x_child, y_child, 8)
    b = mul_bites(x_parent, y_parent, 8)
    c = mul_bites(x_child + x_parent, y_child + y_parent, 8)

    mid = c - a - b
    return b * 65536 + mid * 256 + a


for x in range(1, 100):
    for y in range(1, 100):
        if mul16k(x, y) != x * y:
            print("Ошибка во время тестирования!")
            print("Ожидаемый результат: ", x * y)
            print("Текущий результат: ", mul16k(x, y))
            exit(1)

# Комментарий для теста второго коммита
