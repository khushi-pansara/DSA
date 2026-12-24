def merge_overlapping(arr):
    arr.sort()
    result = []

    for start, end in arr:
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])

    return result


if __name__ == "__main__":
    n = int(input("enter number of intervals: "))
    arr = [list(map(int, input().split())) for _ in range(n)]
    print("merged intervals:", merge_overlapping(arr))