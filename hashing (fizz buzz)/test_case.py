from logic import fizz_buzz
import random
assert fizz_buzz(5) == [1, 2, "Fizz", 4, "Buzz"]
assert fizz_buzz(3) == [1, 2, "Fizz"]
assert fizz_buzz(15)[-1] == "FizzBuzz"
for _ in range(1000):
    n = random.randint(1, 1000)
    result = fizz_buzz(n)
    assert len(result) == n
    for i, x in enumerate(result, 1):
        expected = "FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else i
        assert x == expected
print("All test cases passed!")