from logic import celebrity
import random
assert celebrity([[0,1,0],[0,0,0],[0,1,0]]) == 1
assert celebrity([[0,1],[1,0]]) == -1
assert celebrity([[0]]) == 0
for _ in range(1000):
    n = random.randint(2,5)
    a = [[random.randint(0,1) if i!=j else 0 for j in range(n)] for i in range(n)]
    celebrity(a)
print("All Test Cases Passed!")