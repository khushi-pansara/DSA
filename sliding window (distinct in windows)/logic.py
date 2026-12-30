def count_distinct(arr, k):
    ans = []
    for i in range(len(arr) - k + 1):
        ans.append(len(set(arr[i:i+k])))
    return ans
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(count_distinct(arr, k))