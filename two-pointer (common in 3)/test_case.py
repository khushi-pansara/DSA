from logic import common
import random
assert common([1,5,10],[5,10,20],[5,10,30]) == [5,10]
assert common([1,2],[3,4],[5,6]) == []
for _ in range(1000):
    a,b,c = [sorted(random.choices(range(20),k=8)) for _ in range(3)]
    assert common(a,b,c) == sorted(set(a)&set(b)&set(c))
print("All Test Cases Passed!")