def closest(a, b, x):
    l, r = 0, len(b)-1
    ans = (0, 0)
    diff = float('inf')
    while l < len(a) and r >= 0:
        s = a[l] + b[r]
        if abs(s-x) < diff:
            diff = abs(s-x)
            ans = (a[l], b[r])
        if s > x:
            r -= 1
        else:
            l += 1
    return ans
if __name__ == "__main__":
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))
    x = int(input())
    print(closest(a,b,x))