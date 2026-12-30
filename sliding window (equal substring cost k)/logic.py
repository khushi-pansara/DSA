def equal_substring(s, t, k):
    left = cost = ans = 0
    for right in range(len(s)):
        cost += abs(ord(s[right]) - ord(t[right]))
        while cost > k:
            cost -= abs(ord(s[left]) - ord(t[left]))
            left += 1
        ans = max(ans, right - left + 1)
    return ans
if __name__ == "__main__":
    s = input()
    t = input()
    k = int(input())
    print(equal_substring(s, t, k))