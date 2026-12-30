# 6131 완전 제곱수
n = int(input())
result = 0

for x in range(1, 501):
    for y in range(1, 501):
        if x*x - y*y == n:
            result += 1

print(result)
