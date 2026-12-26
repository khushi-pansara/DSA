import random
from logic import count_set
assert count_set(7) == 3
assert count_set(10) == 2
assert count_set(15) == 4
assert count_set(0) == 0
assert count_set(8) == 1
for _ in range(1000):
    n = random.randint(0, 10000)
    assert count_set(n) == bin(n).count('1')
print("All test cases passed!")