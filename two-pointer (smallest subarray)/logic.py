def smallest_subarray(arr, target):
    left = total = 0
    ans = float('inf')
    for right in range(len(arr)):
        total += arr[right]
        while total >= target:
            ans = min(ans, right-left+1)
            total -= arr[left]
            left += 1
    return 0 if ans == float('inf') else ans
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    target = int(input())
    print(smallest_subarray(arr, target))