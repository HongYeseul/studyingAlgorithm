# 2309 일곱 난쟁이
arr = [int(input()) for _ in range(9)]
result = []

def solve():
    for a in range(0, 9):
        for b in range(a + 1, 9):
            for c in range(b + 1, 9):
                for d in range(c + 1, 9):
                    for e in range(d+1, 9):
                        for f in range(e+1, 9):
                            for g in range(f+1, 9):
                                s = arr[a] + arr[b] + arr[c] + arr[d] + arr[e] + arr[f] + arr[g]
                                if s == 100:
                                    return [arr[a], arr[b], arr[c], arr[d], arr[e], arr[f], arr[g]]

result = solve()

result.sort()
for x in result:
    print(x)
