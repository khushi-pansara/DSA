from logic import isomorphic_strings
import random
assert isomorphic_strings("egg", "add") == True
assert isomorphic_strings("foo", "bar") == False
assert isomorphic_strings("paper", "title") == True
assert isomorphic_strings("ab", "aa") == False
for _ in range(1000):
    n = random.randint(1, 1000)
    s = ''.join(random.choices("abcde", k=n))
    t = ''.join(random.choices("abcde", k=n))
    assert isomorphic_strings(s, t) == (
        len(set(zip(s, t))) == len(set(s)) == len(set(t))
    )
print("All test cases passed!")