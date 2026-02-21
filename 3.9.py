def fast_mul_gen(y):
    if y == 0:
        return " return 0"
    elif y == 1:
        return " return x"
        
    lines = ["    result = x"]
    for _ in range(y - 1):
        lines.append("    result = result + x")
    lines.append("    return result")
    return "\n".join(lines)


y = 3
code = f"def f(x):\n{fast_mul_gen(y)}"
if code != "def f(x):\n    result = x\n    result = result + x\n    result = result + x\n    return result":
    print("Ошибка при тестировании")

# Комментарий для третьего коммита
