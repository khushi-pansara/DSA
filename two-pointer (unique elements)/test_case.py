from logic import unique_elements
import random
assert unique_elements([1,2,2,3,3,4]) == [1,2,3,4]
assert unique_elements([1,1,1]) == [1]
for _ in range(1000):
    arr = [random.randint(1,100) for _ in range(20)]
    assert unique_elements(arr) == list(dict.fromkeys(arr))
print("All Test Cases Passed!")