import random
from logic import insert_interval
assert insert_interval([[1,3],[6,9]], [2,5]) == [[1,5],[6,9]]
assert insert_interval([[1,2],[3,5]], [2,4]) == [[1,5]]
assert insert_interval([[1,5]], [2,3]) == [[1,5]]
assert insert_interval([], [2,5]) == [[2,5]]
assert insert_interval([[1,2],[6,8]], [3,5]) == [[1,2],[3,5],[6,8]]
for _ in range(1000):
    n = random.randint(0, 100)
    arr = []
    for i in range(n):
        s = random.randint(1, 1000)
        arr.append([s, s + random.randint(1, 100)])
    new = [10, 50]
    all_arr = sorted(arr + [new])
    expected = []
    for s, e in all_arr:
        if expected and s <= expected[-1][1]:
            expected[-1][1] = max(expected[-1][1], e)
        else:
            expected.append([s, e])
    assert insert_interval(arr.copy(), new.copy()) == expected
print("All test cases passed!")