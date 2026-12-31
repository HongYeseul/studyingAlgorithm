n = int(input())
arr = []

for _ in range (n):
    x = int(input())

    result = True
    for i in range(2, 1_000_001):
        if x % i == 0:
            print("NO")
            result = False
            break
    if result:
        print("YES")
