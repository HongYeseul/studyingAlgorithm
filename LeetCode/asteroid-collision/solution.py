from collections import deque

class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = deque()

        for x in asteroids:
            if not stack or x > 0:
                stack.append(x)
                
            else: # 음수 = 왼쪽으로 이동
                isLive = True
                top = stack[-1] if stack else None
                if top and top < 0 and x < 0:
                    stack.append(x)
                    continue
                
                while top and top > 0 and top <= abs(x):
                    n = stack.pop()
                    top = stack[-1] if stack else None
                    if n == abs(x):
                        isLive = False
                        break

                if top and top > 0:
                    isLive = False
  
                if isLive:
                    stack.append(x)
        
        return list(stack)
