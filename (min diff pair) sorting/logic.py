def min_diff_pair(arr):
    arr.sort()
    return min(arr[i+1] - arr[i] for i in range(len(arr)-1))
if __name__ == "__main__":
    arr = list(map(int, input("enter numbers:").split()))
    print("minimum difference:", min_diff_pair(arr))
