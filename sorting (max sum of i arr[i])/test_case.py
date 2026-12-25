import random
from logic import max_sum
assert max_sum([1, 2, 3]) == 8
assert max_sum([4, 3, 2, 1]) == 20
assert max_sum([5, 5, 5]) == 15
assert max_sum([1, 1, 1]) == 3
assert max_sum([10]) == 0
for _ in range(1000):
    arr = [random.randint(1, 100000) for _ in range(random.randint(1, 1000))]
    expected = sum(i * x for i, x in enumerate(sorted(arr)))
    assert max_sum(arr.copy()) == expected
print("All test cases passed!")