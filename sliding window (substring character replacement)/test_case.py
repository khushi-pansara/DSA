from logic import character_replacement
import random
import string
assert character_replacement("ABAB", 2) == 4
assert character_replacement("AABABBA", 1) == 4
assert character_replacement("AAAA", 0) == 4
assert character_replacement("ABCDE", 1) == 2
for _ in range(1000):
    s = ''.join(random.choices("ABC", k=random.randint(1, 100)))
    k = random.randint(0, 10)
    assert character_replacement(s, k) >= 1
print("All test cases passed")