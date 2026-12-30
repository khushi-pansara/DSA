from logic import max_sum
import random
assert max_sum([1, 2, 3, 4, 5], 2) == 9
assert max_sum([2, 1, 5, 1, 3], 3) == 9
assert max_sum([1, 2, 3], 1) == 3
for _ in range(1000):
    n = random.randint(2, 100)
    arr = [random.randint(1, 100) for _ in range(n)]
    k = random.randint(1, n)
    expected = max(sum(arr[i:i+k]) for i in range(n-k+1))
    assert max_sum(arr, k) == expected
print("All Test Cases Passed!")