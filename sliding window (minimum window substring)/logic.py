def minWindow(s, t):
    left = 0
    need = {}
    for c in t:
        need[c] = need.get(c, 0) + 1
    count = len(t)
    start = 0
    ans = float('inf')
    for right, c in enumerate(s):
        if need.get(c, 0) > 0:
            count -= 1
        need[c] = need.get(c, 0) - 1
        while count == 0:
            if right - left + 1 < ans:
                start, ans = left, right - left + 1
            need[s[left]] += 1
            if need[s[left]] > 0:
                count += 1
            left += 1
    return s[start:start + ans] if ans != float('inf') else "-1"
if __name__ == "__main__":
    for _ in range(int(input())):
        s, t = input(), input()
        print(minWindow(s, t))