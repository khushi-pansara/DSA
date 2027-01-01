from logic import smallestWindow
import random
assert smallestWindow("012") == 3
assert smallestWindow("0120") == 3
assert smallestWindow("111") == -1
assert smallestWindow("012012") == 3
assert smallestWindow("001122") == 4
for _ in range(1000):
    s = ''.join(random.choices('012', k=10))
    expected = min(
        (j-i+1 for i in range(len(s)) for j in range(i, len(s))
         if set(s[i:j+1]) == {'0', '1', '2'}),
        default=-1
    )
    assert smallestWindow(s) == expected
print("All test cases passed!")