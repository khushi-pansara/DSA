import random
from logic import minimize_moves
assert minimize_moves([1, 2, 3]) == 2
assert minimize_moves([5, 5, 5]) == 0
assert minimize_moves([1, 10, 5]) == 9
assert minimize_moves([2, 8]) == 6
assert minimize_moves([7]) == 0
for _ in range(1000):
    arr = [random.randint(1, 100000) for _ in range(random.randint(1, 1000))]
    assert minimize_moves(arr.copy()) == max(arr) - min(arr)
print("All test cases passed!")