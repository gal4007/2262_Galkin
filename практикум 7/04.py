n = int(input())
v = list(map(int, input().split()))

min_v = min(v)
totalWater = 0

for x in v:
    if x == min_v:
        break
    totalWater += x - min_v

print(totalWater)
