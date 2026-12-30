def chocolate_distribution(arr, m):
    arr.sort()
    if m > len(arr) or m <= 0:
        return -1
    ans = float('inf')
    for i in range(len(arr)-m+1):
        ans = min(ans, arr[i+m-1] - arr[i])
    return ans
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    m = int(input())
    print(chocolate_distribution(arr, m))