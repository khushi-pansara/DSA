def count_subarrays(arr, k):
    left = 0
    product = 1
    count = 0
    for right in range(len(arr)):
        product *= arr[right]
        while left <= right and product >= k:
            product //= arr[left]
            left += 1
        count += right - left + 1
    return count
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(count_subarrays(arr, k))
