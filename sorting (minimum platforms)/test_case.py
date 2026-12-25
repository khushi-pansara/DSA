import random
from logic import min_platforms
assert min_platforms([900, 940, 950, 1100], [910, 1200, 1120, 1130]) == 3
assert min_platforms([100, 200], [150, 250]) == 1
assert min_platforms([900, 900], [1000, 1000]) == 2
assert min_platforms([100], [200]) == 1
assert min_platforms([100, 200], [150, 250]) == 1
for _ in range(1000):
    n = random.randint(1, 100)
    arr = [random.randint(100, 2000) for _ in range(n)]
    dep = [x + random.randint(1, 100) for x in arr]
    times = sorted([(x, 1) for x in arr] + [(x, -1) for x in dep], key=lambda x: (x[0], -x[1]))
    count = ans = 0
    for _, v in times:
        count += v
        ans = max(ans, count)
    assert min_platforms(arr.copy(), dep.copy()) == ans
print("All test cases passed!")