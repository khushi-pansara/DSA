def power_of_four(n):
    return n > 0 and (n & (n - 1)) == 0 and (n - 1) % 3 == 0
if __name__ == "__main__":
    n = int(input("Enter number: "))
    print(power_of_four(n))