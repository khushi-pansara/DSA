from logic import closest_triplet
import random
assert closest_triplet([-1,2,1,-4],1) == 2
assert closest_triplet([1,1,1],5) == 3
for _ in range(1000):
    a = random.sample(range(-10,10),5)
    x = random.randint(-10,10)
    closest_triplet(a,x)
print("All Test Cases Passed!")