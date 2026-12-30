from logic import mex_subarrays
import random
assert mex_subarrays([1, 2, 3, 4], 2) == [0, 0, 0]
assert mex_subarrays([0, 1, 2, 3], 2) == [2, 0, 0]
assert mex_subarrays([1, 0, 2, 4], 3) == [3, 1]
for _ in range(1000):
    n = random.randint(2, 100)
    arr = [random.randint(0, 100) for _ in range(n)]
    k = random.randint(1, n)
    expected = []
    for i in range(n-k+1):
        s = set(arr[i:i+k])
        m = 0
        while m in s:
            m += 1
        expected.append(m)
    assert mex_subarrays(arr, k) == expected
print("All Test Cases Passed!")