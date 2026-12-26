import random
from logic import power_of_four
assert power_of_four(4) == True
assert power_of_four(16) == True
assert power_of_four(64) == True
assert power_of_four(8) == False
assert power_of_four(1) == True
assert power_of_four(0) == False
for _ in range(1000):
    n = random.randint(0, 10000)
    assert power_of_four(n) == (
        n > 0 and (n & (n - 1)) == 0 and (n - 1) % 3 == 0
    )
print("All test cases passed!")