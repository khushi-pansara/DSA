def longest_subarray(arr):
    left = ans = 0
    freq = {}
    for right in range(len(arr)):
        freq[arr[right]] = freq.get(arr[right], 0) + 1
        while len(freq) > 2:
            freq[arr[left]] -= 1
            if freq[arr[left]] == 0:
                del freq[arr[left]]
            left += 1
        ans = max(ans, right - left + 1)
    return ans
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(longest_subarray(arr))