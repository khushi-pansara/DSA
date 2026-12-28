from logic import separate_chaining
import random
assert separate_chaining([10, 17], 7) == [[], [], [], [10, 17], [], [], []]
assert separate_chaining([1, 8, 15], 7) == [[], [1, 8, 15], [], [], [], [], []]
for _ in range(1000):
    n = random.randint(1, 1000)
    arr = [random.randint(1, 100000) for _ in range(n)]
    size = random.randint(1, 1000)
    result = separate_chaining(arr, size)
    assert sorted(x for bucket in result for x in bucket) == sorted(arr)
print("All test cases passed!")