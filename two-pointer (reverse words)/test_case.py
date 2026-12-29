from logic import reverse_words
import random
assert reverse_words("I Love Python") == "Python Love I"
assert reverse_words("Hello World") == "World Hello"
for _ in range(1000):
    a = [str(random.randint(1,100)) for _ in range(5)]
    s = ' '.join(a)
    assert reverse_words(s) == ' '.join(a[::-1])
print("All Test Cases Passed!")