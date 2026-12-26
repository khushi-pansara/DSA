def only_set_bit(n):
    return n > 0 and (n & (n - 1)) == 0
if __name__ == "__main__":
    n = int(input("Enter number: "))
    print(only_set_bit(n))