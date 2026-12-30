def max_sum(arr, k):
    s = sum(arr[:k])
    ans = s
    for i in range(k, len(arr)):
        s += arr[i] - arr[i-k]
        ans = max(ans, s)
    return ans
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(max_sum(arr, k))