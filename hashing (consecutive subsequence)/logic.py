def consecutive_subsequence(arr):
    s = set(arr)
    return sum(1 for x in s if x - 1 not in s)
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(consecutive_subsequence(arr))