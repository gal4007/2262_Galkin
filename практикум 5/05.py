import math

w, h, s = map(int, input().split())
n = int(input())

trees = []
for _ in range(n):
    x, y = map(int, input().split())
    trees.append((x, y))

def route_key(point):
    x, y = point
    k = x // s
    if k % 2 == 0:
        return (k, y, x)
    else:
        return (k, -y, x)

trees.sort(key=route_key)

total_distance = 0.0
for i in range(1, n):
    x1, y1 = trees[i - 1]
    x2, y2 = trees[i]
    total_distance += math.hypot(x2 - x1, y2 - y1)

print(total_distance)
