import random
from logic import one_odd
assert one_odd([1, 2, 3, 2, 3, 1, 3]) == 3
assert one_odd([5, 5, 7]) == 7
assert one_odd([4, 4, 6, 6, 9]) == 9
assert one_odd([8]) == 8
assert one_odd([1, 1, 2, 2, 3]) == 3
for _ in range(1000):
    odd = random.randint(1, 10000)
    arr = [odd] * random.choice([1, 3, 5])
    for _ in range(random.randint(1, 20)):
        x = random.randint(1, 10000)
        arr.extend([x, x])
    random.shuffle(arr)
    assert one_odd(arr) == odd
print("All test cases passed!")