from logic import count_substrings
import random
assert count_substrings("pqpqs", 2) == 7
assert count_substrings("aab", 1) == 4
assert count_substrings("abc", 3) == 1
for _ in range(1000):
    s = ''.join(random.choices("abc", k=random.randint(1, 100)))
    k = random.randint(1, 3)
    assert count_substrings(s, k) >= 0
print("All test cases passed")