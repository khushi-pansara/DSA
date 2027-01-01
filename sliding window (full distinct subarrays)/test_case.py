from logic import full_distinct
import random
assert full_distinct([1, 2, 3]) == 6
assert full_distinct([1, 2, 1]) == 5
assert full_distinct([1, 1, 1]) == 3
assert full_distinct([1, 2, 3, 4]) == 10
for _ in range(1000):
    arr = [random.randint(1, 10) for _ in range(100)]
    assert full_distinct(arr) >= 0
print("All test cases passed")