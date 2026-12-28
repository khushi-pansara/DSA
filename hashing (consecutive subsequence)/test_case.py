from logic import consecutive_subsequence
import random
assert consecutive_subsequence([100,56,5,6,102,58,101,57,7,103,59]) == 3
assert consecutive_subsequence([10,100,105]) == 3
assert consecutive_subsequence([1,2,3,4]) == 1
assert consecutive_subsequence([1,3,5,7]) == 4
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = random.sample(range(1, 100001), n)
    s = set(arr)
    expected = sum(1 for x in s if x-1 not in s)
    assert consecutive_subsequence(arr) == expected
print("All test cases passed!")