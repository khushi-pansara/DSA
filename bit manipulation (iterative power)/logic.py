def iterative_power(a, b):
    result = 1
    while b > 0:
        result *= a
        b -= 1
    return result
if __name__ == "__main__":
    a, b = map(int, input("Enter a and b: ").split())
    print(iterative_power(a, b))