n = int(input())

classmaters = []

for i in range(n):
    a = input()
    classmaters.append(a)

flag = False
ans  = []

for i in range(1, n -1):
    if(classmaters[i-1] == classmaters[i+1]):
        flag =True
        ans.append(i+1)

if (flag == False):
    print(-1)
else:
    print(*ans)

