from logic import min_swaps
import random
assert min_swaps([1, 0, 1, 0, 1]) == 1
assert min_swaps([1, 1, 0, 0, 1]) == 1
assert min_swaps([1, 1, 1]) == 0
assert min_swaps([0, 0, 0]) == 0
for _ in range(1000):
    n = random.randint(1, 100)
    arr = [random.randint(0, 1) for _ in range(n)]
    k = arr.count(1)
    expected = min(
        arr[i:i+k].count(0)
        for i in range(n-k+1)
    ) if k else 0
    assert min_swaps(arr) == expected
print("All Test Cases Passed!")