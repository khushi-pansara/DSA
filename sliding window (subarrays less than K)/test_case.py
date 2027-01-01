from logic import count_subarrays
import random
import math
assert count_subarrays([1, 2, 3, 4], 10) == 7
assert count_subarrays([1, 1, 1], 2) == 6
assert count_subarrays([2, 3, 4], 1) == 0
assert count_subarrays([10, 5, 2, 6], 100) == 8
assert count_subarrays([1, 2, 1], 3) == 6
for _ in range(1000):
    arr = [random.randint(1, 10) for _ in range(random.randint(1, 20))]
    k = random.randint(1, 100)
    expected = sum(
        1 for i in range(len(arr))
        for j in range(i, len(arr))
        if math.prod(arr[i:j+1]) < k
    )
    assert count_subarrays(arr, k) == expected
print("All test cases passed!")