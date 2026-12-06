def read_whole_number():
    """"Return a whole number 0 or more, None when nothing."""
    try:
        text = input("Type a whole number to check (or press Enter to quit): ").strip()
    except EOFError:
        return None
    if text == "":
        return None
    if not text.isdecimal() or len(text) > 1000:
        print("Please type a whole number like 153 digits or less.")
    return int(text)

def is_armstrong_number(n):
    """Return (True Or Falsse, digit steps ). One step = one digit raised to the power of the number of digits."""
    d = len(str(n))
    total = 0
    steps = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        total += digit ** d
        temp = temp // 10
        steps = steps + 1
    return total == n, steps

for n in [0, 1, 9, 10, 153, 154, 370, 371, 407]:
    ok, steps = is_armstrong_number(n)
    if ok:
        print(f"{n:>5} is an Armstrong number with {steps} digit steps.")
    else:
        print(f"{n:>5} is not an Armstrong number with {steps} digit steps.")

print()
n = read_whole_number()
if n is None:
    print("No number entered checked.")
else:
    ok, steps = is_armstrong_number(n)
    print(n, "is an Armstrong number:", ok, "digit steps:", steps)
    if ok:
        print(f"{n:>5} is an Armstrong number with {steps} digit steps.")
    else:
        print(f"{n:>5} is not an Armstrong number with {steps} digit steps.")

