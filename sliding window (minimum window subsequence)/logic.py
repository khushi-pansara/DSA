def minWindow(S, T):
    dp = [-1] * (len(T) + 1)
    ans = ""
    for i, ch in enumerate(S):
        for j in range(len(T), 0, -1):
            if ch == T[j - 1]:
                if j == 1:
                    dp[j] = i
                elif dp[j - 1] != -1:
                    dp[j] = dp[j - 1]
        if dp[-1] != -1:
            start = dp[-1]
            if not ans or i - start + 1 < len(ans):
                ans = S[start:i + 1]
    return ans if ans else "-1"
if __name__ == "__main__":
    for _ in range(int(input())):
        S = input().strip()
        T = input().strip()
        print(minWindow(S, T))