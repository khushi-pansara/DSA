import random
from logic import sort_binary
assert sort_binary([1, 0, 1, 0]) == [0, 0, 1, 1]
assert sort_binary([0, 0, 1]) == [0, 0, 1]
assert sort_binary([1, 1, 1]) == [1, 1, 1]
assert sort_binary([0, 0, 0]) == [0, 0, 0]
assert sort_binary([1]) == [1]
for _ in range(1000):
    arr = [random.randint(0, 1) for _ in range(random.randint(1, 1000))]
    assert sort_binary(arr.copy()) == sorted(arr)
print("All test cases passed!")