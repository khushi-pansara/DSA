def smallest_window(s, t):
    d = {}
    for c in t:
        d[c] = d.get(c, 0) + 1
    l = start = count = 0
    ans = len(s) + 1
    for r in range(len(s)):
        if s[r] in d:
            d[s[r]] -= 1
            if d[s[r]] >= 0:
                count += 1
        while count == len(t):
            if r-l+1 < ans:
                ans, start = r-l+1, l
            if s[l] in d:
                d[s[l]] += 1
                if d[s[l]] > 0:
                    count -= 1
            l += 1
    return s[start:start+ans] if ans <= len(s) else "-1"
if __name__ == "__main__":
    s = input()
    t = input()
    print(smallest_window(s, t))