from logic import subarray_sum
import random
def brute(arr, target):
    for i in range(len(arr)):
        total = 0
        for j in range(i, len(arr)):
            total += arr[j]
            if total == target:
                return [i+1, j+1]
    return [-1]
assert subarray_sum([15,2,4,8,9,5,10,23], 23) == [2,5]
assert subarray_sum([1,10,4,0,3,5], 7) == [3,5]
assert subarray_sum([1,4], 0) == [-1]
for _ in range(1000):
    n = random.randint(1, 100)
    arr = [random.randint(0, 50) for _ in range(n)]
    target = random.randint(0, 500)
    assert subarray_sum(arr, target) == brute(arr, target)
print("All test cases passed!")