import random
from logic import merge
assert merge([1, 4, 7], [2, 3, 6]) == ([1, 2, 3], [4, 6, 7])
assert merge([1, 2], [3, 4]) == ([1, 2], [3, 4])
assert merge([5, 6], [1, 2]) == ([1, 2], [5, 6])
assert merge([], [1, 2]) == ([], [1, 2])
assert merge([1], [2]) == ([1], [2])
for _ in range(1000):
    a = sorted(random.randint(1, 1000) for _ in range(random.randint(1, 100)))
    b = sorted(random.randint(1, 1000) for _ in range(random.randint(1, 100)))
    result = sorted(a + b)
    expected = (result[:len(a)], result[len(a):])
    assert merge(a.copy(), b.copy()) == expected
print("All test cases passed!")