def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return sorted(left + right)
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(merge_sort(arr))