def swap_odd_even(n):
    return ((n & 0xAAAAAAAA) >> 1) | ((n & 0x55555555) << 1)
if __name__ == "__main__":
    n = int(input("Enter number: "))
    print(swap_odd_even(n))