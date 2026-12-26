import random
from logic import missing_number
assert missing_number([1, 2, 4, 5], 5) == 3
assert missing_number([1, 3, 4, 5], 5) == 2
assert missing_number([2, 3, 4, 5], 5) == 1
assert missing_number([1, 2, 3, 4], 5) == 5
assert missing_number([], 1) == 1
for _ in range(1000):
    n = random.randint(1, 100)
    missing = random.randint(1, n)
    arr = [i for i in range(1, n + 1) if i != missing]
    random.shuffle(arr)
    assert missing_number(arr, n) == missing
print("All test cases passed!")