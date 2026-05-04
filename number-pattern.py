def is_increasing(n):
    n = str(n)
    for i in range(len(n)-1):
        if n[i] >= n[i+1]:
            return "NO"
    return "YES"