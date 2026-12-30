def max_xor(arr, k):
    x = 0
    for i in arr[:k]:
        x ^= i
    ans = x
    for i in range(k, len(arr)):
        x ^= arr[i-k]
        x ^= arr[i]
        ans = max(ans, x)
    return ans
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(max_xor(arr, k))