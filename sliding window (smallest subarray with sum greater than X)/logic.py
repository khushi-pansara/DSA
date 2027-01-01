def smallestSubWithSum(x, arr):
    left = 0
    current_sum = 0
    min_length = float('inf')
    for right in range(len(arr)):
        current_sum += arr[right]
        while current_sum > x:
            min_length = min(min_length, right - left + 1)
            current_sum -= arr[left]
            left += 1
    if min_length == float('inf'):
        return 0
    return min_length
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        n, x = map(int, input().split())
        arr = list(map(int, input().split()))
        print(smallestSubWithSum(x, arr))