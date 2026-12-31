n = int(input())
arr = []

for i in range (n):
    arr.append(list(map(int,input().split())))

result = 0

for x in range(1, 10):
    for y in range(1, 10):
        for z in range(1, 10):
            if x == y or y == z or z == x:
                continue
            
            cnt = 0
            for num, strike, ball in arr:
                a = num // 100
                num %= 100
                b = num // 10
                num %= 10
                c = num

                strikeCout = 0
                ballCount = 0
                if x == a:
                    strikeCout += 1
                if y == b:
                    strikeCout += 1
                if z == c:
                    strikeCout += 1
                
                if a == y or a == z:
                    ballCount += 1
                if b == x or b == z:
                    ballCount += 1
                if c == x or c ==y:
                    ballCount += 1
                
                if strike == strikeCout and ball == ballCount:
                    cnt += 1
            
            if n == cnt:
                result += 1

print(result)
