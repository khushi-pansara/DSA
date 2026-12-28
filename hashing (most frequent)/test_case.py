from logic import most_frequent
import random
from collections import Counter
assert most_frequent([1, 2, 2, 3]) == 2
assert most_frequent([5, 5, 5, 2]) == 5
assert most_frequent([1, 1, 2, 2]) == 1
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    freq = Counter(arr)
    expected = max(freq, key=freq.get)
    assert most_frequent(arr) == expected
print("All test cases passed!")