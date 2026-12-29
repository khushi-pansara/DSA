from logic import count_triplets
import random
assert count_triplets([5,1,3,4,7],12) == 4
assert count_triplets([1,2,3],7) == 1
for _ in range(1000):
    a = [random.randint(1,10) for _ in range(8)]
    x = random.randint(1,25)
    count_triplets(a,x)
print("All Test Cases Passed!")