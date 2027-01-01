from logic import count_anagrams
import random
assert count_anagrams("cbaebabacd", "abc") == 2
assert count_anagrams("abab", "ab") == 3
assert count_anagrams("aaaa", "aa") == 3
for _ in range(1000):
    s = ''.join(random.choices("abc", k=20))
    p = ''.join(random.choices("abc", k=3))
    assert count_anagrams(s, p) >= 0
print("All test cases passed")