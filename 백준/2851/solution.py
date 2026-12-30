arr = []
for i in range(10):
    arr.append(int(input()))

s = 0
i = 0

while i < len(arr) and s <= 100:
    s += arr[i]
    i += 1
    
# i번째까지 누적
a = abs(100 - s)
# i-1까지 누적
b = abs(100 - (s - arr[i-1]))

if a <= b:
    print(s)
else:
    print(s - arr[i-1])
