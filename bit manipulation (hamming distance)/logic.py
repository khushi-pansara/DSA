def hamming_distance(a, b):
    return bin(a ^ b).count('1')
if __name__ == "__main__":
    a, b = map(int, input("Enter two numbers: ").split())
    print(hamming_distance(a, b))