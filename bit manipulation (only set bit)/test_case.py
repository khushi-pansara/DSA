import random
from logic import only_set_bit
assert only_set_bit(8) == True
assert only_set_bit(7) == False
assert only_set_bit(1) == True
assert only_set_bit(16) == True
assert only_set_bit(0) == False
for _ in range(1000):
    n = random.randint(0, 10000)
    assert only_set_bit(n) == (n > 0 and (n & (n - 1)) == 0)
print("All test cases passed!")