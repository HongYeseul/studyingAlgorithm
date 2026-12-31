N, K = map(int, input().split())
arr = []

for _ in range(N):
    arr.append(list(map(int, input().split())))

힘_후보 = {a for a,b,c in arr}
민첩_후보 = {b for a,b,c in arr}
result = float('inf')

for 힘 in 힘_후보:
    for 민첩 in 민첩_후보:
        지능_목록 = []

        for a,b,c in arr:
            if 힘>=a and 민첩>=b:
                지능_목록.append(c)

        if len(지능_목록) < K:
            continue
        
        지능_목록.sort()
        result = min(result, 지능_목록[K-1] + 힘 + 민첩)

print(result)
