def merge(a, b):
    arr = sorted(a + b)
    return arr[:len(a)], arr[len(a):]
if __name__ == "__main__":
    n = int(input())
    a = list(map(int, input().split()))
    m = int(input())
    b = list(map(int, input().split()))
    print(merge(a, b))