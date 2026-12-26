import random
from logic import gray_codes
assert gray_codes(1) == [0, 1]
assert gray_codes(2) == [0, 1, 3, 2]
assert gray_codes(3) == [0, 1, 3, 2, 6, 7, 5, 4]
assert gray_codes(0) == [0]
for _ in range(1000):
    n = random.randint(1, 10)
    result = gray_codes(n)
    assert len(result) == 2 ** n
    assert len(set(result)) == 2 ** n
    for i in range(len(result) - 1):
        x = result[i] ^ result[i + 1]
        assert x & (x - 1) == 0
print("All test cases passed!")