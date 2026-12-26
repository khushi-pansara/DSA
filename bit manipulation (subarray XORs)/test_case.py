import random
from logic import subarray_xors
assert subarray_xors([1, 2, 3]) == 10
assert subarray_xors([4, 5]) == 10
assert subarray_xors([1, 1, 1]) == 4
assert subarray_xors([0, 0, 0]) == 0
assert subarray_xors([7]) == 7
for _ in range(1000):
    arr = [random.randint(0, 100) for _ in range(random.randint(1, 100))]
    total = 0
    for i in range(len(arr)):
        xor = 0
        for j in range(i, len(arr)):
            xor ^= arr[j]
            total += xor
    assert subarray_xors(arr) == total
print("All test cases passed!")