import random
from logic import sum_pair_xors
assert sum_pair_xors([1, 2, 3]) == 6
assert sum_pair_xors([4, 5, 6]) == 6
assert sum_pair_xors([1, 1, 1]) == 0
assert sum_pair_xors([2, 4]) == 6
assert sum_pair_xors([0, 7]) == 7
for _ in range(1000):
    arr = [random.randint(0, 10000) for _ in range(random.randint(1, 100))]
    expected = sum(arr[i] ^ arr[j]
                   for i in range(len(arr))
                   for j in range(i + 1, len(arr)))
    assert sum_pair_xors(arr) == expected
print("All test cases passed!")