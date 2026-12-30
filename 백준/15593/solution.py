n = int(input())
arr = []

for i in range (n):
    arr.append(list(map(int,input().split())))

result = 0
for i in range(n):
    s = set()
    for x in range(n):
        if x == i:
            continue
        
        for time in range(arr[x][0]+1, arr[x][1]+1):
            s.add(time)
    result = max(len(s), result)

print(result)
