def pair_sums(arr, k):
    if len(arr) % 2:
        return False
    freq = [0] * k
    for x in arr:
        freq[x % k] += 1
    if freq[0] % 2:
        return False
    for i in range(1, (k + 1) // 2):
        if freq[i] != freq[k - i]:
            return False
    if k % 2 == 0 and freq[k // 2] % 2:
        return False
    return True
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(pair_sums(arr, k))