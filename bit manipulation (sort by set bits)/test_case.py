import random
from logic import sort_by_set_bits
assert sort_by_set_bits([5, 3, 7, 10]) == [7, 3, 5, 10]
assert sort_by_set_bits([1, 2, 4, 8]) == [1, 2, 4, 8]
assert sort_by_set_bits([7, 6, 3, 1]) == [7, 3, 6, 1]
assert sort_by_set_bits([8, 4, 2, 1]) == [1, 2, 4, 8]
for _ in range(1000):
    arr = [random.randint(0, 10000) for _ in range(random.randint(1, 100))]
    result = sort_by_set_bits(arr.copy())
    expected = sorted(arr, key=lambda x: (-bin(x).count('1'), x))
    assert result == expected
print("All test cases passed!")