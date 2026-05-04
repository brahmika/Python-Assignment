def is_armstrong(n):
    temp = n
    s = 0

    while temp > 0:
        d = temp % 10
        s += d**3
        temp //= 10

    return "YES" if s == n else "NO"