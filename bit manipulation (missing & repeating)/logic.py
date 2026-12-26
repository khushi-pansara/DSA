def missing_repeating(arr):
    n = len(arr)
    missing = repeating = 0
    for i in range(1, n + 1):
        if i not in arr:
            missing = i
    for x in arr:
        if arr.count(x) > 1:
            repeating = x
            break
    return missing, repeating
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(*missing_repeating(arr))