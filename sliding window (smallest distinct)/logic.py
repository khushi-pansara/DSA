def smallest_distinct(s):
    d = set(s)
    count = {}
    l = ans = 0
    res = len(s)
    for r in range(len(s)):
        count[s[r]] = count.get(s[r], 0) + 1
        while len(count) == len(d):
            res = min(res, r-l+1)
            count[s[l]] -= 1
            if count[s[l]] == 0:
                del count[s[l]]
            l += 1
    return res
if __name__ == "__main__":
    s = input()
    print(smallest_distinct(s))