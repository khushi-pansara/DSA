import random
from logic import merge_sort
assert merge_sort([5, 2, 4, 1]) == [1, 2, 4, 5]
assert merge_sort([3, 3, 1]) == [1, 3, 3]
assert merge_sort([9, 7, 5]) == [5, 7, 9]
assert merge_sort([1]) == [1]
assert merge_sort([]) == []
for _ in range(1000):
    arr = [random.randint(-100000, 100000) for _ in range(random.randint(1, 1000))]
    assert merge_sort(arr.copy()) == sorted(arr)
print("All test cases passed!")