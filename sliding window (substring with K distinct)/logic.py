def count_substrings(s, k):
    def at_most(k):
        d = {}
        l = ans = 0
        for r in range(len(s)):
            d[s[r]] = d.get(s[r], 0) + 1
            while len(d) > k:
                d[s[l]] -= 1
                if d[s[l]] == 0:
                    del d[s[l]]
                l += 1
            ans += r - l + 1
        return ans
    return at_most(k) - at_most(k - 1)
if __name__ == "__main__":
    s = input()
    k = int(input())
    print(count_substrings(s, k))