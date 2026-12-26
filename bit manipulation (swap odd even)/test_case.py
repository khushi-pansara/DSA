import random
from logic import swap_odd_even
assert swap_odd_even(10) == 5
assert swap_odd_even(5) == 10
assert swap_odd_even(0) == 0
assert swap_odd_even(15) == 15
assert swap_odd_even(1) == 2
for _ in range(1000):
    n = random.randint(0, 10000)
    expected = ((n & 0xAAAAAAAA) >> 1) | ((n & 0x55555555) << 1)
    assert swap_odd_even(n) == expected
print("All test cases passed!")