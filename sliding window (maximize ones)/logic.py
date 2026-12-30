def maximize_ones(arr, k):
    left = zeros = ans = 0
    for right in range(len(arr)):
        if arr[right] == 0:
            zeros += 1
        while zeros > k:
            if arr[left] == 0:
                zeros -= 1
            left += 1
        ans = max(ans, right - left + 1)
    return ans
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    k = int(input())
    print(maximize_ones(arr, k))