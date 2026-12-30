def min_swaps(arr):
    k = arr.count(1)
    if k == 0:
        return 0
    zeros = arr[:k].count(0)
    ans = zeros
    for i in range(k, len(arr)):
        zeros += (arr[i] == 0) - (arr[i - k] == 0)
        ans = min(ans, zeros)
    return ans
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(min_swaps(arr))