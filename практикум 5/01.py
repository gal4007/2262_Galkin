def f(arr, size):
    ans = [0.0] * size
    
    ans[0] = (2*arr[0] + arr[1])/3
    ans[size-1] = (2 * arr[size-1] + arr[size-2])/3

    for i in range(1,size - 1):
        ans[i] = (arr[i-1] + arr[i] + arr[i+1])/3

    return ans

    
n, m = map(int, input().split())

numbers = list(map(float, input().split())) 

for i in range(m):
    numbers = f(numbers, n)

print(*numbers)