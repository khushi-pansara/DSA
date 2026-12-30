from logic import count_distinct
import random
assert count_distinct([1, 2, 1, 3, 4, 2, 3], 4) == [3, 4, 4, 3]
assert count_distinct([1, 1, 1, 1], 2) == [1, 1, 1]
assert count_distinct([1, 2, 3], 2) == [2, 2]
for _ in range(1000):
    n = random.randint(2, 100)
    arr = [random.randint(0, 100) for _ in range(n)]
    k = random.randint(1, n)
    expected = [len(set(arr[i:i+k])) for i in range(n-k+1)]
    assert count_distinct(arr, k) == expected
print("All Test Cases Passed!")