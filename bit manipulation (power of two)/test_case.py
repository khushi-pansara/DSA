import random
from logic import power_of_two
assert power_of_two(2) == True
assert power_of_two(4) == True
assert power_of_two(8) == True
assert power_of_two(10) == False
assert power_of_two(0) == False
assert power_of_two(1) == True
for _ in range(1000):
    n = random.randint(0, 10000)
    assert power_of_two(n) == (n > 0 and (n & (n - 1)) == 0)
print("All test cases passed!")