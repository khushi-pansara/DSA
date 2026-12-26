import random
from logic import missing_repeating
assert missing_repeating([1, 3, 3]) == (2, 3)
assert missing_repeating([4, 3, 6, 2, 1, 1]) == (5, 1)
assert missing_repeating([2, 2]) == (1, 2)
assert missing_repeating([1, 2, 2, 4]) == (3, 2)
assert missing_repeating([1, 1]) == (2, 1)
for _ in range(1000):
    n = random.randint(2, 100)
    missing = random.randint(1, n)
    repeating = random.randint(1, n)
    while repeating == missing:
        repeating = random.randint(1, n)
    arr = [i for i in range(1, n + 1) if i != missing]
    arr.append(repeating)
    random.shuffle(arr)
    assert missing_repeating(arr) == (missing, repeating)
print("All test cases passed!")