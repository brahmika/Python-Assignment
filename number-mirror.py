def palindrome_number(n):
    return "PALINDROME" if str(n) == str(n)[::-1] else "NOT PALINDROME"