def longest_consecutive(arr):
    s = set(arr)
    longest = 0
    for x in s:
        if x - 1 not in s:
            count = 1
            while x + count in s:
                count += 1
            longest = max(longest, count)
    return longest
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(longest_consecutive(arr))