# 14568 2017 연세대학교 교내 프로그래밍 경시대회
n = int(input())
result = 0

for x in range(1, n):
    for y in range(1, n):
        for z in range(1, n):
            if x+y+z == n and z >= y+2 and x % 2 == 0:
                result += 1
    

print(result)
