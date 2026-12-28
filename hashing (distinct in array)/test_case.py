from logic import distinct_in_array
import random
assert distinct_in_array([1, 2, 2, 3]) == 3
assert distinct_in_array([5, 5, 5]) == 1
assert distinct_in_array([1, 2, 3, 4]) == 4
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    assert distinct_in_array(arr) == len(set(arr))
print("All test cases passed!")