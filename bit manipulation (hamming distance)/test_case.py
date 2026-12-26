import random
from logic import hamming_distance
assert hamming_distance(1, 4) == 2
assert hamming_distance(7, 10) == 3
assert hamming_distance(5, 5) == 0
assert hamming_distance(0, 7) == 3
assert hamming_distance(8, 0) == 1
for _ in range(1000):
    a = random.randint(0, 10000)
    b = random.randint(0, 10000)
    assert hamming_distance(a, b) == bin(a ^ b).count('1')
print("All test cases passed!")