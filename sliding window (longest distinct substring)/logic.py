def longest_distinct(s):
    seen = {}
    left = 0
    ans = 0
    for right in range(len(s)):
        if s[right] in seen and seen[s[right]] >= left:
            left = seen[s[right]] + 1
        seen[s[right]] = right
        ans = max(ans, right - left + 1)
    return ans
if __name__ == "__main__":
    s = input()
    print(longest_distinct(s))