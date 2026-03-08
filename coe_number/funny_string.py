def funny_string(s):
    n = len(s)
    for i in range(1, n):
        # Absolute difference between adjacent characters in s
        diff1 = abs(ord(s[i]) - ord(s[i - 1]))
        # Absolute difference between adjacent characters in reversed s
        # r[i] = s[n - 1 - i], r[i-1] = s[n - 1 - (i-1)] = s[n - i]
        diff2 = abs(ord(s[n - 1 - i]) - ord(s[n - i]))
        
        if diff1 != diff2:
            return "Not Funny"
    return "Funny"
