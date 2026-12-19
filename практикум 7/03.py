n, m = map(int, input().split())
path = list(map(int, input().split()))

matrix = []
for _ in range(n):
    matrix.append([0] * n)

for i in range(m - 1):
    u = path[i] - 1
    v = path[i + 1] - 1
    matrix[u][v] = 1
    matrix[v][u] = 1

for row in matrix:
    print(*row)
