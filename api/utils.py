ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

def encode_base62(num: int) -> str:
    if num == 0:
        return ALPHABET[0]
    base = len(ALPHABET)
    s = []
    while num:
        num, rem = divmod(num, base)
        s.append(ALPHABET[rem])
    return ''.join(reversed(s))
