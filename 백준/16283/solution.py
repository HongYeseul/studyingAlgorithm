# 16283 Farm
a, b, n, w = map(int, input().split())
result = []

for x in range(1, n):
    y = n - x
    z = (a * x) + (b * y)

    if z == w:
        result.append([x, y])

if len(result) == 1:
    print(*result[0])
else:
    print(-1)
