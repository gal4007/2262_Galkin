n,m = map(int, input().split())

ans = list(range(1, n+1))

for i in range(m):
    a,b = map(int, input().split())
    q = ans[a-1]
    ans[a-1] = ans[b-1]
    ans[b-1] = q

print(*ans)