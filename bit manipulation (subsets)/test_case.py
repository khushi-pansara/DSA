import random
from itertools import combinations
from logic import subsets
assert subsets([1, 2]) == [[], [1], [1, 2], [2]]
assert subsets([1, 2, 3]) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
assert subsets([5]) == [[], [5]]
assert subsets([]) == [[]]
for _ in range(1000):
    arr = random.sample(range(1, 10001), random.randint(1, 10))
    expected = sorted([list(c) for r in range(len(arr) + 1)
                       for c in combinations(sorted(arr), r)])
    assert subsets(arr) == expected
print("All test cases passed!")