def count_subarrays(arr, k):
    def solve(k):
        if k < 0:
            return 0
        freq = {}
        left = pairs = ans = 0
        for right, x in enumerate(arr):
            pairs += freq.get(x, 0)
            freq[x] = freq.get(x, 0) + 1
            while pairs > k:
                y = arr[left]
                freq[y] -= 1
                pairs -= freq[y]
                left += 1
            ans += right - left + 1
        return ans
    return solve(k) - solve(k - 1)
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(count_subarrays(arr, k))