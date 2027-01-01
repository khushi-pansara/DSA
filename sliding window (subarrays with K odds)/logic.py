def count_subarrays(arr, k):
    def at_most(k):
        if k < 0:
            return 0
        left = odd = count = 0
        for right in range(len(arr)):
            odd += arr[right] % 2
            while odd > k:
                odd -= arr[left] % 2
                left += 1
            count += right - left + 1
        return count
    return at_most(k) - at_most(k - 1)
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(count_subarrays(arr, k))