import random
from logic import sort_ternary
assert sort_ternary([2, 0, 1, 2, 1]) == [0, 1, 1, 2, 2]
assert sort_ternary([2, 2, 0]) == [0, 2, 2]
assert sort_ternary([1, 0, 2]) == [0, 1, 2]
assert sort_ternary([0, 0, 0]) == [0, 0, 0]
assert sort_ternary([1]) == [1]
for _ in range(1000):
    arr = [random.randint(0, 2) for _ in range(random.randint(1, 1000))]
    assert sort_ternary(arr.copy()) == sorted(arr)
print("All test cases passed!")