def count_anagrams(s, p):
    d = {}
    for c in p:
        d[c] = d.get(c, 0) + 1
    left = ans = 0
    for right in range(len(s)):
        d[s[right]] = d.get(s[right], 0) - 1
        if right - left + 1 > len(p):
            d[s[left]] += 1
            left += 1
        if right - left + 1 == len(p) and all(v == 0 for v in d.values()):
            ans += 1
    return ans
if __name__ == "__main__":
    s = input()
    p = input()
    print(count_anagrams(s, p))