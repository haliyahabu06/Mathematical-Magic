def read_whole_number():
    """"Return a whole number 0 or more, None when nothing."""
    try:
        text = input("prompt ").strip()
    except EOFError:
        return None
    if text == "":
        return None
    if not text.isdecimal() or len(text) > 13 or int(text) > 1000000000:
        print("Please type a whole number from 0 to 1000000000.")
    return None
    return int(text)

def factors_brute(n):
    """Brute force factors of n. Return a list of factors."""
    found = []
    checks = 0
    for i in range(1, n + 1):
        checks =checks +1
        if n % i == 0:
            found.append(i)
            return found,checks
        









def factors_pairs(n):
    """Try i only while i * i <= n. Return a list of factors."""
    found = []
    checks = 0
    for i in range(1, n + 1):
        checks =checks +1
        if i * i > n:
            break
        if n % i == 0:
            found.append(i)
            if i != n // i:
                found.append(n // i)
    return found,checks

print("Factors of 100 are", factors_brute(100))
print("Factors of 100 are", factors_pairs(100))
print("Factors of 1000000000 are", factors_brute(1000000000))
print("Factors of 1000000000 are", factors_pairs(1000000000))