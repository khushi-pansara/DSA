from logic import first_negative
import random
assert first_negative([12, -1, -7, 8, -15, 30], 3) == [-1, -1, -7, -15]
assert first_negative([1, 2, 3, 4], 2) == [0, 0, 0]
assert first_negative([-1, -2, -3], 2) == [-1, -2]
for _ in range(1000):
    n = random.randint(2, 100)
    arr = [random.randint(-100, 100) for _ in range(n)]
    k = random.randint(1, n)
    expected = [
        next((x for x in arr[i:i+k] if x < 0), 0)
        for i in range(n-k+1)
    ]
    assert first_negative(arr, k) == expected
print("All Test Cases Passed!")