import random
from logic import sort_by_length
def generate_random(n):
    return [''.join(random.choices("abc", k=random.randint(1, 10))) for _ in range(n)]
if __name__ == "__main__":
    assert sort_by_length(["apple", "hi", "cat"]) == ["hi", "cat", "apple"]
    assert sort_by_length(["abcd", "a", "abc"]) == ["a", "abc", "abcd"]
    test_data = generate_random(1000)
    assert sort_by_length(test_data) == sorted(test_data, key=len)
    print("all test cases passed")