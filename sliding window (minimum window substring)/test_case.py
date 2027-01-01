from logic import minWindow
import random
assert minWindow("ADOBECODEBANC", "ABC") == "BANC"
assert minWindow("a", "a") == "a"
assert minWindow("a", "aa") == "-1"
assert minWindow("abc", "bc") == "bc"
assert minWindow("aa", "aa") == "aa"
for _ in range(1000):
    s = ''.join(random.choices('abc', k=10))
    t = ''.join(random.choices('abc', k=3))
    result = minWindow(s, t)
    if result != "-1":
        assert all(result.count(c) >= t.count(c) for c in set(t))
print("All test cases passed!")