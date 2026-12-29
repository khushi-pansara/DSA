from logic import three_sum
import random
assert three_sum([-1,0,1,2,-1,-4]) == [[-1,-1,2],[-1,0,1]]
assert three_sum([0,0,0]) == [[0,0,0]]
assert three_sum([1,2,3]) == []
for _ in range(1000):
    a = [random.randint(-10,10) for _ in range(8)]
    three_sum(a)
print("All Test Cases Passed!")