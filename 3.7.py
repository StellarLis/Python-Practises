def mul_bites(x, y, bites):
    x &= (2 ** bites - 1)
    y &= (2 ** bites - 1)
    return x * y


def mul16(x, y):
    x_low = x & 0xFF
    y_low = y & 0xFF;
    x_high = (x >> 8) & 0xFF;
    y_high = (y >> 8) & 0xFF;

    a = mul_bites(x_low, y_low, 8)
    b = mul_bites(x_low, y_high, 8)
    c = mul_bites(x_high, y_low, 8)
    d = mul_bites(x_high, y_high, 8)

    return (d << 16) + ((b + c) << 8) + a