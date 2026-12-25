def max_sum(arr):
    n = len(arr)
    arr.sort()
    return sum(i * arr[i] for i in range(n))
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(max_sum(arr))