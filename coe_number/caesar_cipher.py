def caesar_cipher(s, k):
    res = []
    k = k % 26
    for char in s:
        if 'a' <= char <= 'z':
            # Lowercase
            new_char = chr(((ord(char) - ord('a') + k) % 26) + ord('a'))
            res.append(new_char)
        elif 'A' <= char <= 'Z':
            # Uppercase
            new_char = chr(((ord(char) - ord('A') + k) % 26) + ord('A'))
            res.append(new_char)
        else:
            # Non-alphabetic
            res.append(char)
    return "".join(res)
