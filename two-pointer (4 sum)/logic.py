def four_sum(a, target):
    a.sort()
    ans = set()
    for i in range(len(a)):
        for j in range(i+1, len(a)):
            l, r = j+1, len(a)-1
            while l < r:
                s = a[i]+a[j]+a[l]+a[r]
                if s == target:
                    ans.add((a[i],a[j],a[l],a[r]))
                    l += 1
                    r -= 1
                elif s < target:
                    l += 1
                else:
                    r -= 1
    return [list(x) for x in sorted(ans)]
if __name__ == "__main__":
    a = list(map(int,input().split()))
    t = int(input())
    print(four_sum(a,t))