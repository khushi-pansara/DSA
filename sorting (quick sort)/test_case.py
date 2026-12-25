import random
from logic import quick_sort
assert quick_sort([3, 1, 2]) == [1, 2, 3]
assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert quick_sort([2, 2, 1]) == [1, 2, 2]
assert quick_sort([7]) == [7]
assert quick_sort([]) == []
for _ in range(1000):
    arr = [random.randint(-100000, 100000) for _ in range(random.randint(1, 1000))]
    assert quick_sort(arr.copy()) == sorted(arr)
print("All test cases passed!")