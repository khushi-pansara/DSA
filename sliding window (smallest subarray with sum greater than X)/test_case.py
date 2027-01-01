from logic import smallestSubWithSum
import random
assert smallestSubWithSum(51, [1, 4, 45, 6, 0, 19]) == 3
assert smallestSubWithSum(100, [1, 10, 5, 2, 7]) == 0
assert smallestSubWithSum(9, [1, 2, 3, 4, 5]) == 3
assert smallestSubWithSum(5, [6]) == 1
assert smallestSubWithSum(10, [1, 2, 3, 4, 5]) == 3
for _ in range(1000):
    n = random.randint(1, 100)
    arr = [random.randint(1, 1000) for _ in range(n)]
    x = random.randint(1, 50000)
    expected = 0
    for i in range(n):
        total = 0
        for j in range(i, n):
            total += arr[j]
            if total > x:
                length = j - i + 1
                if expected == 0 or length < expected:
                    expected = length
                break
    actual = smallestSubWithSum(x, arr)
    assert actual == expected
print("All test cases passed!")