from logic import union
import random
assert union([1, 2], [2, 3]) == [1, 2, 3]
assert union([4, 5], [5, 6]) == [4, 5, 6]
assert union([1, 1], [1, 2]) == [1, 2]
for _ in range(1000):
    a = [random.randint(1, 100000) for _ in range(random.randint(1, 1000))]
    b = [random.randint(1, 100000) for _ in range(random.randint(1, 1000))]
    assert union(a, b) == sorted(set(a) | set(b))
print("All test cases passed!")