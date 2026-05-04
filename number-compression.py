def compression_count(n):
    count = 0
    while n % 2 == 0:
        n //= 2
        count += 1
    return count