from logic import count_subarrays
import random
assert count_subarrays([1, 1, 2, 1, 1], 3) == 2
assert count_subarrays([2, 4, 6], 1) == 0
assert count_subarrays([1, 2, 1, 2, 1], 2) == 4
assert count_subarrays([1, 1, 1], 1) == 3
assert count_subarrays([2, 2, 2], 0) == 6
for _ in range(1000):
    arr = [random.randint(1, 100) for _ in range(random.randint(1, 20))]
    k = random.randint(0, len(arr))
    expected = sum(
        1
        for i in range(len(arr))
        for j in range(i, len(arr))
        if sum(x % 2 for x in arr[i:j+1]) == k
    )
    assert count_subarrays(arr, k) == expected
print("All test cases passed!")