n = int(input())
arr = []

for i in range (n):
    arr.append(list(map(int,input().split())))

result = 0
for x in range(0, 100):
    for y in range(0, 100):

        # 만약 각 색종이 안에 존재하는 위치라면
        isInSquare = False
        for a, b in arr:
            if a <= x < (a+10) and b <= y < (b+10):
                isInSquare = True
                break
        if isInSquare:
            result+=1

print(result)
