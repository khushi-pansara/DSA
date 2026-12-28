from logic import is_subset
import random
from collections import Counter
assert is_subset([1, 2], [1, 2, 3]) == True
assert is_subset([1, 4], [1, 2, 3]) == False
assert is_subset([2, 2], [1, 2, 2, 3]) == True
for _ in range(1000):
    a = [random.randint(1, 100000) for _ in range(random.randint(1, 1000))]
    b = a + [random.randint(1, 100000) for _ in range(random.randint(1, 1000))]
    random.shuffle(b)
    assert is_subset(a, b) == True
print("All test cases passed!")