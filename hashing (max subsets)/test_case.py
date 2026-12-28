from logic import minimum_subsets
import random
from collections import Counter
assert minimum_subsets([1, 2, 3, 4]) == 1
assert minimum_subsets([1, 2, 3, 3]) == 2
assert minimum_subsets([5, 5, 5]) == 3
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    assert minimum_subsets(arr) == max(Counter(arr).values())
print("All test cases passed!")