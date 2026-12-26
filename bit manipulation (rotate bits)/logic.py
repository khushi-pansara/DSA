def rotate_bits(n, k):
    k %= 32
    return ((n << k) | (n >> (32 - k))) & 0xFFFFFFFF
if __name__ == "__main__":
    n, k = map(int, input("Enter n and k: ").split())
    print(rotate_bits(n, k))
