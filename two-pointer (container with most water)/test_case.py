from logic import max_water
import random
assert max_water([1,8,6,2,5,4,8,3,7]) == 49
assert max_water([1,1]) == 1
for _ in range(1000):
    a = [random.randint(0,10) for _ in range(random.randint(2,8))]
    ans = max(min(a[i],a[j])*(j-i)
              for i in range(len(a)) for j in range(i+1,len(a)))
    assert max_water(a) == ans
print("All Test Cases Passed!")