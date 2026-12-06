def roman_to_int(text):
    VALUES = {
        "I": 1, "V": 5, "X": 10, "L": 50,
        "C": 100, "D": 500, "M": 1000
    }
    
    
    for letter in text:
        if letter not in VALUES:
            return None, 0
            
    total = 0
    steps = 0
    
    for i in range(len(text)):
        steps += 1  
        value = VALUES[text[i]]
        if i + 1 < len(text) and VALUES[text[i]] < VALUES[text[i + 1]]:
            total = total - value
        else:
            total = total + value
            
    return total, steps


def show(roman_text):
    total, steps = roman_to_int(roman_text)
    if total is None:
        print(f"Input: '{roman_text}' -> Invalid Roman numeral.")
    else:
        print(f"Input: '{roman_text}' -> Integer: {total} (Steps taken: {steps})")


show("XIV")
show("MCMXCIV")
show("ABC")
