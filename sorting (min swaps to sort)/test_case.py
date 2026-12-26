import random
from logic import min_swaps
assert min_swaps([4, 3, 2, 1]) == 2
assert min_swaps([1, 5, 4, 3, 2]) == 2
assert min_swaps([1, 2, 3]) == 0
assert min_swaps([3, 1, 2]) == 2
for _ in range(1000):
    arr = random.sample(range(1, 10001), random.randint(1, 100))
    assert min_swaps(arr.copy()) >= 0
print("All test cases passed!")