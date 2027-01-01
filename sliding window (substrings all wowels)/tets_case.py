from logic import count_substrings
import random
assert count_substrings("aeiou") == 1
assert count_substrings("aaeiou") == 2
assert count_substrings("aeioua") == 3
assert count_substrings("abcde") == 0
assert count_substrings("aeeiioouu") == 2
for _ in range(1000):
    s = ''.join(random.choices("aeioubcdfg", k=random.randint(1, 20)))
    expected = 0
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            seen.add(s[j])
            if set("aeiou").issubset(seen):
                expected += 1
    assert count_substrings(s) == expected
print("All test cases passed!")