n = int(input())
a = [0] + list(map(int, input().split()))

path = []
curr = 1

while a[curr] != 0:
    path.append(curr)
    curr = a[curr]

fullPath = path + [curr] + path[::-1]
print(*fullPath)
