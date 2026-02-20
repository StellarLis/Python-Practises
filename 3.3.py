def f(n):
    first = n + n
    second = first + first
    third = second + second
    return third - (n - third)

print(f(5))