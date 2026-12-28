from logic import longest_consecutive
import random
assert longest_consecutive([1, 2, 3, 5, 6]) == 3
assert longest_consecutive([10, 5, 12, 3, 4]) == 3
assert longest_consecutive([1, 1, 2, 2]) == 2
assert longest_consecutive([7, 7, 7]) == 1
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    s = set(arr)
    expected = 0
    for x in s:
        if x - 1 not in s:
            count = 1
            while x + count in s:
                count += 1
            expected = max(expected, count)
    assert longest_consecutive(arr) == expected
print("All test cases passed!")