from logic import smallest_window
import random
assert smallest_window("ADOBECODEBANC", "ABC") == "BANC"
assert smallest_window("timetopractice", "toc") == "toprac"
assert smallest_window("abc", "d") == "-1"
for _ in range(1000):
    s = ''.join(random.choices("abc", k=20))
    t = ''.join(random.choices("abc", k=3))
    ans = smallest_window(s, t)
    assert ans == "-1" or all(ans.count(c) >= t.count(c) for c in set(t))
print("All test cases passed")