# 17945 통학의 신

a, b = map(int, input().split())
result = []

for i in range(-1000, 1001):
    n = (i*i) + (2*i*a) + b
    if n == 0:
        result.append(i)

print(*result)
