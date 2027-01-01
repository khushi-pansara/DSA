def longest_k_distinct(s, k):
    count = {}
    left = ans = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        if len(count) == k:
            ans = max(ans, right - left + 1)
    return ans
if __name__ == "__main__":
    s = input()
    k = int(input())
    print(longest_k_distinct(s, k))