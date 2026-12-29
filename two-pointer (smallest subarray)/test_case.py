from logic import smallest_subarray
import random
assert smallest_subarray([2,3,1,2,4,3], 7) == 2
assert smallest_subarray([1,2,3], 7) == 0
for _ in range(1000):
    arr = [random.randint(1,100) for _ in range(20)]
    target = random.randint(1,1000)
    expected = 0
    for i in range(len(arr)):
        total = 0
        for j in range(i,len(arr)):
            total += arr[j]
            if total >= target:
                length = j-i+1
                if expected == 0 or length < expected:
                    expected = length
                break
    assert smallest_subarray(arr,target) == expected
print("All Test Cases Passed!")