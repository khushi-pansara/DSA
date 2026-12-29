from logic import two_sum
import random
assert two_sum([1, 2, 3, 4, 6], 6) == [1, 3]
assert two_sum([2, 3, 5, 8], 10) == [0, 3]
assert two_sum([1, 2, 3], 10) == [-1, -1]
for _ in range(1000):
    arr = sorted(random.randint(1, 1000) for _ in range(20))
    target = random.randint(1, 2000)
    expected = [-1, -1]
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                expected = [i, j]
                break
        if expected != [-1, -1]:
            break
    result = two_sum(arr, target)
    assert (result == [-1, -1]) == (expected == [-1, -1])
print("All Test Cases Passed!")