import random
from logic import candy_cost
assert candy_cost([3, 2, 1, 4], 2) == [3, 7]
assert candy_cost([1, 2, 3, 4, 5], 4) == [1, 5]
assert candy_cost([1, 2, 3, 4, 5], 1) == [6, 12]
assert candy_cost([5, 1, 2], 0) == [8, 8]
assert candy_cost([10], 3) == [10, 10]
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    k = random.randint(0, 100)

    s = sorted(arr)
    expected = [
        sum(s[:(n + k) // (k + 1)]),
        sum(s[-((n + k) // (k + 1)):])
    ]

    assert candy_cost(arr.copy(), k) == expected

print("All test cases passed!")