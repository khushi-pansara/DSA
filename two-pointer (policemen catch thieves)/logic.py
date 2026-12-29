def catch_thieves(a, k):
    p = [i for i,x in enumerate(a) if x == 'P']
    t = [i for i,x in enumerate(a) if x == 'T']
    i = j = ans = 0
    while i < len(p) and j < len(t):
        if abs(p[i]-t[j]) <= k:
            ans += 1
            i += 1
            j += 1
        elif p[i] < t[j]:
            i += 1
        else:
            j += 1
    return ans
if __name__ == "__main__":
    a = input().split()
    k = int(input())
    print(catch_thieves(a, k))