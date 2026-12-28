from logic import count_frequencies
import random
from collections import Counter
assert count_frequencies([1, 2, 2, 3]) == {1: 1, 2: 2, 3: 1}
assert count_frequencies([5, 5, 5]) == {5: 3}
assert count_frequencies([1, 2, 3]) == {1: 1, 2: 1, 3: 1}
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    assert count_frequencies(arr) == dict(Counter(arr))
print("All test cases passed!")