from logic import equal_substring
import random
import string
def brute(s, t, k):
    ans = 0
    for i in range(len(s)):
        cost = 0
        for j in range(i, len(s)):
            cost += abs(ord(s[j]) - ord(t[j]))
            if cost <= k:
                ans = max(ans, j - i + 1)
    return ans
assert equal_substring("abcd", "bcdf", 3) == 3
assert equal_substring("abcd", "cdef", 3) == 1
assert equal_substring("abcd", "acde", 0) == 1
for _ in range(1000):
    n = random.randint(1, 100)
    s = ''.join(random.choices(string.ascii_lowercase, k=n))
    t = ''.join(random.choices(string.ascii_lowercase, k=n))
    k = random.randint(0, 100)
    assert equal_substring(s, t, k) == brute(s, t, k)
print("All test cases passed!")