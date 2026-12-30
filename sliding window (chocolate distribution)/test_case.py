from logic import chocolate_distribution
import random
assert chocolate_distribution([7, 3, 2, 4, 9, 12, 56], 3) == 2
assert chocolate_distribution([1, 2, 3, 4], 2) == 1
assert chocolate_distribution([10, 20, 30], 1) == 0
assert chocolate_distribution([1, 2], 3) == -1
for _ in range(1000):
    n = random.randint(2, 100)
    arr = [random.randint(1, 100) for _ in range(n)]
    m = random.randint(1, n)
    s = sorted(arr)
    expected = min(s[i+m-1] - s[i] for i in range(n-m+1))
    assert chocolate_distribution(arr, m) == expected
print("All Test Cases Passed!")