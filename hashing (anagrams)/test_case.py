from logic import anagrams
import random
assert anagrams("listen", "silent") == True
assert anagrams("hello", "world") == False
assert anagrams("aabb", "bbaa") == True
assert anagrams("abc", "ab") == False
for _ in range(1000):
    n = random.randint(1, 1000)
    s1 = ''.join(random.choices("abcdef", k=n))
    s2 = ''.join(random.sample(s1, len(s1)))
    assert anagrams(s1, s2) == True
print("All test cases passed!")