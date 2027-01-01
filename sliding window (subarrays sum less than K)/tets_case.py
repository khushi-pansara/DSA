from logic import count_subarrays
import random
assert count_subarrays([1, 2, 3, 4], 7) == 7
assert count_subarrays([1, 1, 1], 2) == 3
assert count_subarrays([2, 3, 1], 4) == 3
assert count_subarrays([1, 2, 1], 3) == 3
assert count_subarrays([5, 1, 1], 3) == 3
assert count_subarrays([1, 2, 3], 0) == 0
for _ in range(1000):
    arr = [random.randint(0, 10) for _ in range(random.randint(1, 20))]
    k = random.randint(0, 100)
    expected = sum(
        1
        for i in range(len(arr))
        for j in range(i, len(arr))
        if sum(arr[i:j+1]) < k
    )
    assert count_subarrays(arr, k) == expected
print("All test cases passed!")