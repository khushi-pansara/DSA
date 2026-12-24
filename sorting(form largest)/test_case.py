import random
from logic import form_largest

def generate_random(n):
    return [random.randint(1, 500000) for _ in range(n)]

if __name__ == "__main__":
    assert form_largest([3, 30, 34, 5, 9]) == "9534330"
    assert form_largest([10, 2]) == "210"
    assert form_largest([1, 11, 111]) == "111111"

    test_data = generate_random(1000)
    expected = ''.join(sorted(map(str, test_data),
                      key=lambda x: x * 10, reverse=True))
    assert form_largest(test_data) == expected

    print("all test cases passed")