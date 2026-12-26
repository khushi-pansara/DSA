import random
from logic import count_total_set
assert count_total_set(3) == 4
assert count_total_set(4) == 5
assert count_total_set(5) == 7
assert count_total_set(0) == 0
assert count_total_set(7) == 12
for _ in range(1000):
    n = random.randint(0, 1000)
    expected = sum(bin(i).count('1') for i in range(1, n + 1))
    assert count_total_set(n) == expected
print("All test cases passed!")