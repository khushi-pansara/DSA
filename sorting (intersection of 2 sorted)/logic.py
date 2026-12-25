def intersection(a, b):
    return sorted(set(a) & set(b))
if __name__ == "__main__":
    n = int(input())
    a = list(map(int, input().split()))
    m = int(input())
    b = list(map(int, input().split()))
    print(intersection(a, b))