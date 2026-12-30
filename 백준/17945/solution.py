# 17945 통학의 신
a, b = map(int, input().split())
result = []

for x in range(-2000, 2001):
    n = (x * x) + (2 * x * a) + b
    
    if n == 0:
        result.append(x)

print(*result)
