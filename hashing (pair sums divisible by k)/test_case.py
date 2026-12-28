from logic import pair_sums
import random
assert pair_sums([2, 4, 1, 3], 5) == True
assert pair_sums([1, 2, 3, 4], 3) == False
assert pair_sums([1, 2, 3], 3) == False
for _ in range(1000):
    n = random.randint(1, 500) * 2
    k = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    result = pair_sums(arr, k)
    freq = [0] * k
    for x in arr:
        freq[x % k] += 1
    expected = freq[0] % 2 == 0
    for i in range(1, (k + 1) // 2):
        expected &= freq[i] == freq[k-i]
    if k % 2 == 0:
        expected &= freq[k//2] % 2 == 0
    assert result == expected
print("All test cases passed!")