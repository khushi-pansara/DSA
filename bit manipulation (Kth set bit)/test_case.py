import random
from logic import kth_set_bit
assert kth_set_bit(10, 1) == 0
assert kth_set_bit(10, 2) == 1
assert kth_set_bit(10, 3) == 0
assert kth_set_bit(10, 4) == 1
assert kth_set_bit(7, 2) == 1
for _ in range(1000):
    n = random.randint(0, 10000)
    k = random.randint(1, 14)
    assert kth_set_bit(n, k) == ((n >> (k - 1)) & 1)
print("All test cases passed!")