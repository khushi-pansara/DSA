def gray_codes(n):
    return [i ^ (i >> 1) for i in range(1 << n)]
if __name__ == "__main__":
    n = int(input("Enter N: "))
    print(gray_codes(n))