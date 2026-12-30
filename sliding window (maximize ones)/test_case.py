from logic import maximize_ones
import random
assert maximize_ones([1, 0, 1, 1, 0, 1], 1) == 4
assert maximize_ones([1, 1, 1, 1], 2) == 4
assert maximize_ones([0, 0, 0], 1) == 1
for _ in range(1000):
    n = random.randint(1, 100)
    arr = [random.randint(0, 1) for _ in range(n)]
    k = random.randint(0, n)
    result = maximize_ones(arr, k)
    assert 0 <= result <= n
print("All test cases passed!")