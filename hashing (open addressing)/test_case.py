from logic import open_addressing
import random
assert open_addressing([10, 17], 7) == [None, None, None, 10, 17, None, None]
assert open_addressing([1, 8, 15], 7) == [None, 1, 8, 15, None, None, None]
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    size = 2 * n + 1
    result = open_addressing(arr, size)
    assert set(arr).issubset(set(result))
print("All test cases passed!")