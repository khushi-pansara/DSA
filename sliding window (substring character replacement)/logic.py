def character_replacement(s, k):
    count = {}
    left = 0
    max_freq = 0
    ans = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        max_freq = max(max_freq, count[s[right]])
        while (right - left + 1) - max_freq > k:
            count[s[left]] -= 1
            left += 1
        ans = max(ans, right - left + 1)
    return ans
if __name__ == "__main__":
    s = input()
    k = int(input())
    print(character_replacement(s, k))