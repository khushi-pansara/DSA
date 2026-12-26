def minimum_missing_positive(arr):
    n = len(arr)
    i = 0
    while i < n:
        if 1 <= arr[i] <= n and arr[arr[i] - 1] != arr[i]:
            arr[arr[i] - 1], arr[i] = arr[i], arr[arr[i] - 1]
        else:
            i += 1
    for i in range(n):
        if arr[i] != i + 1:
            return i + 1
    return n + 1
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(minimum_missing_positive(arr))