from logic import max_xor
import random
assert max_xor([1, 2, 3, 4], 2) == 7
assert max_xor([5, 1, 2, 7], 2) == 5
assert max_xor([1, 2, 3], 1) == 3
for _ in range(1000):
    n = random.randint(2, 100)
    arr = [random.randint(0, 100) for _ in range(n)]
    k = random.randint(1, n)
    expected = max(
        __import__('functools').reduce(lambda a, b: a ^ b, arr[i:i+k], 0)
        for i in range(n-k+1)
    )
    assert max_xor(arr, k) == expected
print("All Test Cases Passed!")