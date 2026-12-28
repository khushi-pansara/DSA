def intersection(a, b):
    return sorted(set(a) & set(b))
if __name__ == "__main__":
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    print(intersection(a, b))