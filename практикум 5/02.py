n  = int(input())
numbers = list(map(int, input().split()))

ans = sorted(numbers, key = lambda x : abs(x)*2 + (1 if x > 0 else 0))
print(*ans)