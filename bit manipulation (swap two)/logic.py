def swap_two(a, b):
    a = a ^ b
    b = a ^ b
    a = a ^ b
    return a, b
if __name__ == "__main__":
    a, b = map(int, input("Enter two numbers: ").split())
    print(*swap_two(a, b))