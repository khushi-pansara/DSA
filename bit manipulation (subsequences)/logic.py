def subsequences(arr):
    result = [[]]
    for x in arr:
        result += [s + [x] for s in result]
    return result
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(subsequences(arr))