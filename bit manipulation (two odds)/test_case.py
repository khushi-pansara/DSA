import random
from logic import two_odds
assert two_odds([1, 2, 3, 2, 1, 4]) == [3, 4]
assert two_odds([5, 5, 7, 8, 8, 9]) == [7, 9]
assert two_odds([10, 20]) == [10, 20]
assert two_odds([1, 1, 2, 3, 3, 4]) == [2, 4]
for _ in range(1000):
    a, b = random.sample(range(1, 10001), 2)
    arr = [a, b]
    for _ in range(random.randint(1, 20)):
        x = random.randint(1, 10000)
        arr.extend([x, x])
    random.shuffle(arr)
    assert two_odds(arr) == sorted([a, b])
print("All test cases passed!")