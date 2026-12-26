import random
from logic import binary_palindrome
assert binary_palindrome(9) == True
assert binary_palindrome(5) == True
assert binary_palindrome(10) == False
assert binary_palindrome(7) == True
assert binary_palindrome(1) == True
assert binary_palindrome(0) == True
for _ in range(1000):
    n = random.randint(0, 10000)
    b = bin(n)[2:]
    assert binary_palindrome(n) == (b == b[::-1])
print("All test cases passed!")