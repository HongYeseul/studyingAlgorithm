# 18310 안테나 

n = int(input())
houses = list(map(int, input().split()))
houses.sort()

mid = (n - 1) // 2


print(houses[mid])
