def count_subarrays(arr, k):
    left = 0
    total = 0
    count = 0
    for right in range(len(arr)):
        total += arr[right]
        while total >= k and left <= right:
            total -= arr[left]
            left += 1
        count += right - left + 1
    return count
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(count_subarrays(arr, k))