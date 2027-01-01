def full_distinct(arr):
    d = set()
    left = ans = 0
    for right in range(len(arr)):
        while arr[right] in d:
            d.remove(arr[left])
            left += 1
        d.add(arr[right])
        ans += right - left + 1
    return ans
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(full_distinct(arr))