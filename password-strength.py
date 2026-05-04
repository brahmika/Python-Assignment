def password_strength(pwd):
    has_digit = any(c.isdigit() for c in pwd)
    has_upper = any(c.isupper() for c in pwd)

    if len(pwd) >= 8 and has_digit and has_upper:
        return "STRONG"
    return "WEAK"