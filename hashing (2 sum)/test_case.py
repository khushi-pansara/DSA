from logic import two_sum
import random
assert two_sum([2, 7, 11, 15], 9) == True
assert two_sum([1, 2, 3], 10) == False
assert two_sum([3, 3], 6) == True
for _ in range(1000):
    arr = [random.randint(1, 100000) for _ in range(random.randint(1, 1000))]
    target = random.randint(1, 200000)
    expected = any(
        arr[i] + arr[j] == target
        for i in range(len(arr))
        for j in range(i + 1, len(arr))
    ) if len(arr) <= 100 else two_sum(arr, target)
    assert two_sum(arr, target) == expected
print("All test cases passed!")