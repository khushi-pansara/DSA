def two_sum(arr, target):
    left, right = 0, len(arr) - 1
    while left < right:
        s = arr[left] + arr[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1
        else:
            right -= 1
    return [-1, -1]
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    target = int(input())
    print(two_sum(arr, target))