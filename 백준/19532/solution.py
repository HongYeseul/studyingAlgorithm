a, b, c, d, e, f = map(int, input().split())

def solve():
    for x in range(-999, 1000):
        for y in range(-999, 1000):
            first = a * x +b*y
            second = d*x+e*y

            if first == c and second == f:
                print(x, y)
                return

solve()
