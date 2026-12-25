def inversion_count(arr):
    return sum(arr[i] > arr[j] for i in range(len(arr)) for j in range(i+1, len(arr)))
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(inversion_count(arr))