def count_triplets(a, x):
    a.sort()
    count = 0
    for i in range(len(a)-2):
        l, r = i+1, len(a)-1
        while l < r:
            if a[i]+a[l]+a[r] < x:
                count += r-l
                l += 1
            else:
                r -= 1
    return count
if __name__ == "__main__":
    a = list(map(int,input().split()))
    x = int(input())
    print(count_triplets(a,x))