import random
from logic import swap_two
assert swap_two(10, 20) == (20, 10)
assert swap_two(5, 8) == (8, 5)
assert swap_two(0, 7) == (7, 0)
assert swap_two(-3, 9) == (9, -3)
for _ in range(1000):
    a = random.randint(-10000, 10000)
    b = random.randint(-10000, 10000)
    assert swap_two(a, b) == (b, a)
print("All test cases passed!")