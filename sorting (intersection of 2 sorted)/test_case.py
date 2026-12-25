import random
from logic import intersection
assert intersection([1, 2, 3], [2, 3, 4]) == [2, 3]
assert intersection([1, 1, 2], [1, 2]) == [1, 2]
assert intersection([1, 2], [3, 4]) == []
assert intersection([5, 6], [5, 6]) == [5, 6]
assert intersection([], [1, 2]) == []
for _ in range(1000):
    a = sorted(random.randint(1, 1000) for _ in range(random.randint(1, 100)))
    b = sorted(random.randint(1, 1000) for _ in range(random.randint(1, 100)))
    assert intersection(a, b) == sorted(set(a) & set(b))
print("All test cases passed!")