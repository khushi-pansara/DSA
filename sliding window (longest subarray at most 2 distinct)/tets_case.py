from logic import longest_subarray
import random
def brute(arr):
    ans = 0
    for i in range(len(arr)):
        for j in range(i, len(arr)):
            if len(set(arr[i:j+1])) <= 2:
                ans = max(ans, j-i+1)
    return ans
assert longest_subarray([1, 2, 1, 2, 3]) == 4
assert longest_subarray([1, 2, 3, 4]) == 2
assert longest_subarray([1, 1, 1]) == 3
for _ in range(1000):
    n = random.randint(1, 100)
    arr = [random.randint(1, 20) for _ in range(n)]
    assert longest_subarray(arr) == brute(arr)
print("All test cases passed!")