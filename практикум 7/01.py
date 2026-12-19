n = int(input())
days = list(map(int, input().split()))

ans = 0

q = 0
for i in range(n):
    if(days[i] > 0):
        q+=1

    if(q > ans):
        ans = q

    if(days[i] <= 0):
        q = 0

print(ans)