n = int(input())

numbers = list(map(int, input().split()))

maximum = -10**11

cnt  = 1
ans = []
for i in range(n):
    if(numbers[i] > maximum):
        maximum = numbers[i]
        cnt = 1
    elif (maximum == numbers[i]):
        cnt+=1
        
    ans.append(maximum)
    ans.append(cnt)


print(*ans)