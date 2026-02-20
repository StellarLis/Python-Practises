def f(n):
    first = n + n
    second = first + first
    third = second + second
    return third - (n - third)


if f(3) != 45:
    print("f(3) должен быть равен 45")

if f(4) != 60:
    print("f(4) должен быть равен 60")