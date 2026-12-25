def min_platforms(arr, dep):
    arr.sort()
    dep.sort()
    i = j = count = ans = 0
    while i < len(arr):
        if arr[i] <= dep[j]:
            count += 1
            ans = max(ans, count)
            i += 1
        else:
            count -= 1
            j += 1
    return ans
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    dep = list(map(int, input().split()))
    print(min_platforms(arr, dep))