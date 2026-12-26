import random
from logic import palindrome_permutation
assert palindrome_permutation("carrace") == True
assert palindrome_permutation("hello") == False
assert palindrome_permutation("aabb") == True
assert palindrome_permutation("abc") == False
assert palindrome_permutation("a") == True
for _ in range(1000):
    s = ''.join(random.choices("abcde", k=random.randint(1, 100)))
    odd = sum(s.count(ch) % 2 for ch in set(s))
    assert palindrome_permutation(s) == (odd <= 1)
print("All test cases passed!")