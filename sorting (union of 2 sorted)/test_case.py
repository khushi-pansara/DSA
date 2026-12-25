import random
from logic import union_sorted
assert union_sorted([1, 2, 3], [2, 3, 4]) == [1, 2, 3, 4]
assert union_sorted([1, 1, 2], [2, 3]) == [1, 2, 3]
assert union_sorted([], [1, 2]) == [1, 2]
assert union_sorted([5, 6], [5, 6]) == [5, 6]
assert union_sorted([1], [2]) == [1, 2]
for _ in range(1000):
    a = sorted(random.randint(1, 1000) for _ in range(random.randint(1, 100)))
    b = sorted(random.randint(1, 1000) for _ in range(random.randint(1, 100)))
    assert union_sorted(a, b) == sorted(set(a + b))
print("All test cases passed!")