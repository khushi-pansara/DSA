import random
from logic import inversion_count
assert inversion_count([2, 4, 1, 3, 5]) == 3
assert inversion_count([5, 4, 3, 2, 1]) == 10
assert inversion_count([1, 2, 3]) == 0
assert inversion_count([2, 2, 1]) == 2
assert inversion_count([1]) == 0
for _ in range(1000):
    arr = [random.randint(1, 1000) for _ in range(random.randint(1, 100))]
    expected = sum(arr[i] > arr[j] for i in range(len(arr)) for j in range(i+1, len(arr)))
    assert inversion_count(arr.copy()) == expected
print("All test cases passed!")