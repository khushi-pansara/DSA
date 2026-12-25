import random
from logic import min_soldiers
assert min_soldiers([5, 6, 3, 2, 1], 2) == 1
assert min_soldiers([3, 5, 6, 7, 9, 10], 4) == 4
assert min_soldiers([2, 4, 6, 8], 2) == 0
assert min_soldiers([1], 5) == 4
assert min_soldiers([1, 2, 3], 1) == 0
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    k = random.randint(1, 100000)

    costs = [(k - x % k) % k for x in arr]
    need = (n + 1) // 2
    expected = sum(sorted(costs)[:need])

    result = min_soldiers(arr, k)

    assert result == expected, "Test Failed!"

print("All test cases passed!")