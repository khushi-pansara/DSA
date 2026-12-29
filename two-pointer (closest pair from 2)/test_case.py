from logic import closest
import random
assert closest([1,4,5,7],[10,20,30,40],32) == (1,30)
assert closest([1,2],[3,4],5) == (1, 4)
for _ in range(1000):
    a = sorted(random.sample(range(1,20),5))
    b = sorted(random.sample(range(1,20),5))
    x = random.randint(1,40)
    p = closest(a,b,x)
    assert abs(sum(p)-x) == min(abs(i+j-x) for i in a for j in b)
print("All Test Cases Passed!")