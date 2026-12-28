def minimum_subsets(arr):
    freq = {}
    for x in arr:
        freq[x] = freq.get(x, 0) + 1
    return max(freq.values())
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(minimum_subsets(arr))