def count_frequencies(arr):
    freq = {}
    for x in arr:
        freq[x] = freq.get(x, 0) + 1
    return freq
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(count_frequencies(arr))