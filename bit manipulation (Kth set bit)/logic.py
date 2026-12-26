def kth_set_bit(n, k):
    return (n >> (k - 1)) & 1
if __name__ == "__main__":
    n, k = map(int, input("Enter n and k: ").split())
    print(kth_set_bit(n, k))