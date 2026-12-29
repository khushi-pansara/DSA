from logic import four_sum
import random
assert four_sum([1,0,-1,0,-2,2],0) == [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
assert four_sum([2,2,2,2],8) == [[2,2,2,2]]
assert four_sum([1,2,3],10) == []
for _ in range(1000):
    a = [random.randint(-5,5) for _ in range(8)]
    t = random.randint(-10,10)
    four_sum(a,t)
print("All Test Cases Passed!")