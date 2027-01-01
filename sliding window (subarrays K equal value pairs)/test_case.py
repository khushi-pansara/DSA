from logic import count_subarrays
import random
assert count_subarrays([1, 1, 1], 1) == 2
assert count_subarrays([1, 2, 1], 1) == 1
assert count_subarrays([1, 2, 3], 0) == 6
assert count_subarrays([1, 1, 1], 3) == 1
for _ in range(1000):
    arr = [random.randint(1, 5) for _ in range(random.randint(1, 20))]
    k = random.randint(0, 20)
    expected = 0
    for i in range(len(arr)):
        freq = {}
        pairs = 0
        for j in range(i, len(arr)):
            x = arr[j]
            pairs += freq.get(x, 0)
            freq[x] = freq.get(x, 0) + 1
            expected += (pairs == k)
    assert count_subarrays(arr, k) == expected
print("All test cases passed!")