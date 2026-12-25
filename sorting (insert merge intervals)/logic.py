def insert_interval(arr, new):
    arr = sorted(arr + [new])
    res = []
    for s, e in arr:
        if res and s <= res[-1][1]:
            res[-1][1] = max(res[-1][1], e)
        else:
            res.append([s, e])
    return res
if __name__ == "__main__":
    n = int(input())
    arr = [list(map(int, input().split())) for _ in range(n)]
    new = list(map(int, input().split()))
    print(insert_interval(arr, new))