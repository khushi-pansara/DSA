import random
from logic import min_diff_pair

def generate_random(n, low, high):
    return [random.randint(low, high) for _ in range(n)]

if __name__ == "__main__":
    assert min_diff_pair([1, 5, 3, 19, 18, 25]) == 1
    assert min_diff_pair([10, 20, 30, 40]) == 10
    assert min_diff_pair([4, 4, 8, 12]) == 0

    test_data = generate_random(1000, 1, 500000)
    assert min_diff_pair(test_data.copy()) == min(
        sorted(test_data)[i+1] - sorted(test_data)[i]
        for i in range(len(test_data)-1)
    )

    print("all test cases passed")