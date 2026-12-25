def surpasser_count(arr):
    return [sum(x > arr[i] for x in arr[i+1:]) for i in range(len(arr))]
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(surpasser_count(arr))