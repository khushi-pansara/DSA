import random
from logic import zeroes_to_end
assert zeroes_to_end([1, 0, 2, 0, 3]) == [1, 2, 3, 0, 0]
assert zeroes_to_end([0, 0, 1]) == [1, 0, 0]
assert zeroes_to_end([1, 2, 3]) == [1, 2, 3]
assert zeroes_to_end([0, 0]) == [0, 0]
assert zeroes_to_end([5]) == [5]
for _ in range(1000):
    arr = [random.randint(0, 10) for _ in range(random.randint(1, 1000))]
    expected = [x for x in arr if x != 0] + [0] * arr.count(0)
    assert zeroes_to_end(arr.copy()) == expected
print("All test cases passed!")