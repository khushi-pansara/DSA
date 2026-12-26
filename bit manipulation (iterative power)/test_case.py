import random
from logic import iterative_power
assert iterative_power(2, 3) == 8
assert iterative_power(5, 2) == 25
assert iterative_power(10, 0) == 1
assert iterative_power(3, 4) == 81
assert iterative_power(7, 1) == 7
for _ in range(1000):
    a = random.randint(0, 20)
    b = random.randint(0, 10)
    assert iterative_power(a, b) == a ** b
print("All test cases passed!")