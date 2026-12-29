def celebrity(a):
    n = len(a)
    x, y = 0, n-1
    while x < y:
        if a[x][y] == 1:
            x += 1
        else:
            y -= 1
    for i in range(n):
        if i != x and (a[x][i] or not a[i][x]):
            return -1
    return x
if __name__ == "__main__":
    a = [[0,1,0],[0,0,0],[0,1,0]]
    print(celebrity(a))