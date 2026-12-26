def min_swaps(arr):
    temp = sorted(arr)
    visited = [False] * len(arr)
    swaps = 0
    for i in range(len(arr)):
        if visited[i] or arr[i] == temp[i]:
            continue
        j = i
        count = 0
        while not visited[j]:
            visited[j] = True
            j = arr.index(temp[j])
            count += 1
        swaps += count - 1
    return swaps
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(min_swaps(arr))