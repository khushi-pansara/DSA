from logic import smallest_distinct
import random
assert smallest_distinct("aabcbcdbca") == 4
assert smallest_distinct("aaab") == 2
assert smallest_distinct("abc") == 3
for _ in range(1000):
    s = ''.join(random.choices("abc", k=random.randint(1, 100)))
    assert smallest_distinct(s) >= len(set(s))
print("All test cases passed")