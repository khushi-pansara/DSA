import random
from logic import rotate_bits
assert rotate_bits(1, 1) == 2
assert rotate_bits(1, 4) == 16
assert rotate_bits(8, 1) == 16
assert rotate_bits(0, 5) == 0
assert rotate_bits(1, 0) == 1
assert rotate_bits(1, 32) == 1
for _ in range(1000):
    n = random.randint(0, 10000)
    k = random.randint(0, 100)
    k %= 32
    expected = ((n << k) | (n >> (32 - k))) & 0xFFFFFFFF if k else n
    assert rotate_bits(n, k) == expected
print("All test cases passed!")