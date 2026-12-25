import random
from logic import surpasser_count
assert surpasser_count([2, 7, 5, 3, 1]) == [3, 0, 0, 0, 0]
assert surpasser_count([1, 2, 3]) == [2, 1, 0]
assert surpasser_count([5, 4, 3]) == [0, 0, 0]
assert surpasser_count([1, 1, 2]) == [1, 1, 0]
assert surpasser_count([4]) == [0]
for _ in range(1000):
    arr = [random.randint(1, 1000) for _ in range(random.randint(1, 100))]
    expected = [sum(x > arr[i] for x in arr[i+1:]) for i in range(len(arr))]
    assert surpasser_count(arr.copy()) == expected
print("All test cases passed!")