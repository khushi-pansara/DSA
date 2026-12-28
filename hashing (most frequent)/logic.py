def most_frequent(arr):
    freq = {}
    for x in arr:
        freq[x] = freq.get(x, 0) + 1
    return max(freq, key=freq.get)
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(most_frequent(arr))