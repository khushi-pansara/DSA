from logic import minWindow
import random
assert minWindow("abcdebdde", "bde") == "bcde"
assert minWindow("abc", "ac") == "abc"
assert minWindow("abc", "d") == "-1"
assert minWindow("geeksforgeeks", "eks") == "eks"
assert minWindow("abcde", "ace") == "abcde"
for _ in range(1000):
    S = ''.join(random.choices('abc', k=random.randint(1, 20)))
    T = ''.join(random.choices('abc', k=random.randint(1, 5)))
    result = minWindow(S, T)
    assert result == "-1" or all(
        c in iter(result) for c in T
    )
print("All test cases passed!")