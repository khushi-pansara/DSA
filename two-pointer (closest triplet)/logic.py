def closest_triplet(a, x):
    a.sort()
    ans = float('inf')
    for i in range(len(a)-2):
        l, r = i+1, len(a)-1
        while l < r:
            s = a[i]+a[l]+a[r]
            if abs(s-x) < abs(ans-x):
                ans = s
            if s < x:
                l += 1
            else:
                r -= 1
    return ans
if __name__ == "__main__":
    a = list(map(int,input().split()))
    x = int(input())
    print(closest_triplet(a,x))