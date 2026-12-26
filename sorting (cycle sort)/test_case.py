import random
from logic import cycle_sort
assert cycle_sort([3, 1, 2]) == [1, 2, 3]
assert cycle_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert cycle_sort([2, 2, 1]) == [1, 2, 2]
assert cycle_sort([7]) == [7]
assert cycle_sort([]) == []
for _ in range(1000):
    arr = [random.randint(0, 100) for _ in range(random.randint(1, 100))]
    assert cycle_sort(arr.copy()) == sorted(arr)
print("All test cases passed!")