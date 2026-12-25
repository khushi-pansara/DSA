import random
from logic import meeting_rooms
assert meeting_rooms([[1, 3], [3, 5]]) == True
assert meeting_rooms([[1, 4], [2, 5]]) == False
assert meeting_rooms([[1, 5], [5, 8]]) == True
assert meeting_rooms([[1, 10]]) == True
assert meeting_rooms([[1, 6], [4, 8]]) == False
for _ in range(1000):
    n = random.randint(1, 100)
    arr = [[s := random.randint(1, 1000),
            s + random.randint(1, 100)] for _ in range(n)]
    expected = all(
        arr[i][1] <= arr[j][0] or arr[j][1] <= arr[i][0]
        for i in range(n) for j in range(i+1, n)
    )
    assert meeting_rooms(arr.copy()) == expected
print("All test cases passed!")