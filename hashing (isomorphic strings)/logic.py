def isomorphic_strings(s, t):
    if len(s) != len(t):
        return False
    return len(set(zip(s, t))) == len(set(s)) == len(set(t))
if __name__ == "__main__":
    s = input()
    t = input()
    print(isomorphic_strings(s, t))