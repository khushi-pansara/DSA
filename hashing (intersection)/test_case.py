from logic import intersection
import random
assert intersection([1, 2, 3], [2, 3, 4]) == [2, 3]
assert intersection([1, 1, 2], [1, 2, 2]) == [1, 2]
assert intersection([4, 5], [6, 7]) == []
for _ in range(1000):
    a = [random.randint(1, 100000) for _ in range(random.randint(1, 1000))]
    b = [random.randint(1, 100000) for _ in range(random.randint(1, 1000))]
    assert intersection(a, b) == sorted(set(a) & set(b))
print("All test cases passed!")