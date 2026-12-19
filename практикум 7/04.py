n = int(input())
v = list(map(int, input().split()))

total_water = 0
current_min = v[0]

for x in v:
    if x < current_min:
        current_min = x
    total_water += current_min

print(total_water)
