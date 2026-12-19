def f(size, c):
    for i in range(size):
        if(c[i] > 269):
            return i+1
    return 0

n = int(input())

cars = list(map(int, input().split()))

if (f(n, cars) == 0):
    print("No crash")
else:
    print("Crash", f(n,cars))