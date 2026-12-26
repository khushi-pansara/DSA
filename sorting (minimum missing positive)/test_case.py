import random
from logic import minimum_missing_positive
def expected(arr):
    x = 1
    while x in arr:
        x += 1
    return x
assert minimum_missing_positive([3, 4, -1, 1]) == 2
assert minimum_missing_positive([1, 2, 0]) == 3
assert minimum_missing_positive([7, 8, 9, 11]) == 1
assert minimum_missing_positive([1, 1, 2, 2]) == 3
assert minimum_missing_positive([1]) == 2
assert minimum_missing_positive([]) == 1
assert minimum_missing_positive([-1, -2, -3]) == 1
for _ in range(1000):
    n = random.randint(1, 100)
    arr = [random.randint(1, 10000) for _ in range(n)]
    result = minimum_missing_positive(arr.copy())
    answer = expected(arr)
    assert result == answer
print("All test cases passed successfully!")