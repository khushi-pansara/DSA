import random
from logic import wave_form
def generate_random(n, low, high):
    return [random.randint(low, high) for _ in range(n)]
if __name__ == "__main__":
    assert wave_form([1, 2, 3, 4, 5]) == [2, 1, 4, 3, 5]
    assert wave_form([5, 4, 3, 2,]) == [4, 5, 2, 3]
    assert wave_form([10, 20, 30]) == [20, 10, 30]
    test_data = generate_random(1000, 1, 500000)
    expected = test_data.copy()
    for i in range(0, len(expected)-1, 2):
        expected[i], expected[i+1] = expected[i+1], expected[i]
    assert wave_form(test_data) == expected
    print("all test cases passed")    