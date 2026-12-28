from logic import roman_to_integer
import random
assert roman_to_integer("III") == 3
assert roman_to_integer("IV") == 4
assert roman_to_integer("IX") == 9
assert roman_to_integer("LVIII") == 58
assert roman_to_integer("MCMXCIV") == 1994
for _ in range(1000):
    n = random.randint(1, 3999)
    num = n
    roman = ""
    for v, s in [(1000,"M"),(500,"D"),(100,"C"),
                 (50,"L"),(10,"X"),(5,"V"),(1,"I")]:
        count, num = divmod(num, v)
        roman += s * count
    assert roman_to_integer(roman) == n
print("All test cases passed!")