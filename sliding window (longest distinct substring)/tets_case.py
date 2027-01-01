from logic import longest_distinct
import random
import string
assert longest_distinct("abcabcbb") == 3
assert longest_distinct("bbbbb") == 1
assert longest_distinct("pwwkew") == 3
assert longest_distinct("abcdef") == 6
assert longest_distinct("") == 0
for _ in range(1000):
    s = ''.join(random.choices(string.ascii_lowercase, k=random.randint(1, 100)))
    assert longest_distinct(s) >= 1
print("All test cases passed")