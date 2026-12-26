import random
from logic import sum_subset_xors
assert sum_subset_xors([1, 2]) == 6
assert sum_subset_xors([1, 2, 3]) == 12
assert sum_subset_xors([5]) == 5
assert sum_subset_xors([0, 0]) == 0
assert sum_subset_xors([]) == 0
for _ in range(1000):
    arr = [random.randint(0, 100) for _ in range(random.randint(1, 10))]
    result = 0
    for mask in range(1 << len(arr)):
        x = 0
        for i in range(len(arr)):
            if mask & (1 << i):
                x ^= arr[i]
        result += x
    assert sum_subset_xors(arr) == result
print("All test cases passed!")