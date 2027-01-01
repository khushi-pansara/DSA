def smallestWindow(s):
    ans = float('inf')
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            seen.add(s[j])
            if len(seen) == 3:
                ans = min(ans, j - i + 1)
                break
    return ans if ans != float('inf') else -1
if __name__ == "__main__":
    for _ in range(int(input())):
        print(smallestWindow(input().strip()))