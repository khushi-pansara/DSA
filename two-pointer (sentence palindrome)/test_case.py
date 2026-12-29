from logic import sentence_palindrome
import random
import string
assert sentence_palindrome("Madam") == True
assert sentence_palindrome("race a car") == False
assert sentence_palindrome("A man, a plan, a canal: Panama") == True
for _ in range(1000):
    s = ''.join(random.choices(string.ascii_letters, k=20))
    clean = ''.join(c.lower() for c in s if c.isalnum())
    assert sentence_palindrome(s) == (clean == clean[::-1])
print("All Test Cases Passed!")