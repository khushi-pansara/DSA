import random
from logic import merge_overlapping

def generate_random(n):
    return [[a, random.randint(a, 500000)] for a in
            [random.randint(1, 500000) for _ in range(n)]]

if __name__ == "__main__":
    assert merge_overlapping([[1, 3], [2, 6], [8, 10], [9, 12]]) == [[1, 6], [8, 12]]
    assert merge_overlapping([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_overlapping([[1, 2], [5, 7]]) == [[1, 2], [5, 7]]

    test_data = generate_random(1000)
    expected = merge_overlapping(test_data.copy())
    assert merge_overlapping(test_data) == expected

    print("all test cases passed")