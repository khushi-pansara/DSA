def cycle_sort(arr):
    for start in range(len(arr)-1):
        item = arr[start]
        pos = start + sum(x < item for x in arr[start+1:])
        if pos == start:
            continue
        while arr[pos] == item:
            pos += 1
        arr[pos], item = item, arr[pos]
        while pos != start:
            pos = start + sum(x < item for x in arr[start+1:])
            while arr[pos] == item:
                pos += 1
            arr[pos], item = item, arr[pos]
    return arr
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(cycle_sort(arr))