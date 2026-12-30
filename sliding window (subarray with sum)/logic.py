def subarray_sum(arr, target):
    left = total = 0
    for right in range(len(arr)):
        total += arr[right]
        while total > target and left <= right:
            total -= arr[left]
            left += 1
        if total == target and left <= right:
            return [left + 1, right + 1]
    return [-1]
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    target = int(input())
    print(subarray_sum(arr, target))