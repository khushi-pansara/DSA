import random
from logic import max_consecutive_ones
assert max_consecutive_ones([1, 1, 0, 1, 1, 1]) == 3
assert max_consecutive_ones([1, 0, 1, 1]) == 2
assert max_consecutive_ones([0, 0, 0]) == 0
assert max_consecutive_ones([1, 1, 1, 1]) == 4
assert max_consecutive_ones([0, 1, 0, 1]) == 1
for _ in range(1000):
    arr = [random.randint(0, 1) for _ in range(random.randint(1, 100))]
    count = maximum = 0
    for x in arr:
        count = count + 1 if x == 1 else 0
        maximum = max(maximum, count)
    assert max_consecutive_ones(arr) == maximum
print("All test cases passed!")