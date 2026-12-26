import random
from logic import subsequences
assert subsequences([1, 2]) == [[], [1], [2], [1, 2]]
assert subsequences([1, 2, 3]) == [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
assert subsequences([5]) == [[], [5]]
assert subsequences([]) == [[]]
for _ in range(1000):
    arr = [random.randint(1, 100) for _ in range(random.randint(1, 10))]
    result = subsequences(arr)
    assert len(result) == 2 ** len(arr)
print("All test cases passed!")