def subsets(arr):
    result = [[]]
    for x in sorted(arr):
        result += [s + [x] for s in result]
    return sorted(result)
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(subsets(arr))