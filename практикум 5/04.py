n,m = map(int, input().split())

a = []

for i in range(n):
    b = list(map(int,input().split()))
    a.append(b)

a1 = []

for j in range(m):
    b1 = []
    for i in range(n):
        b1.append(a[i][j])
    a1.append(b1)

for b1 in a1:
    print(*b1)