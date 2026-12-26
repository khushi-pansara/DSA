def power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0
if __name__ == "__main__":
    n = int(input("Enter number: "))
    print(power_of_two(n))