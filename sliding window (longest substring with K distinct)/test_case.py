from logic import longest_k_distinct
import random
assert longest_k_distinct("aabacbebebe", 3) == 7
assert longest_k_distinct("aaaa", 1) == 4
assert longest_k_distinct("abc", 2) == 2
assert longest_k_distinct("abc", 4) == 0
for _ in range(1000):
    s = ''.join(random.choices("abc", k=random.randint(1, 100)))
    k = random.randint(1, 3)
    assert longest_k_distinct(s, k) <= len(s)
print("All test cases passed")