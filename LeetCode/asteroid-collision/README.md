# 735. Asteroid Collision

- 플랫폼: LeetCode
- 난이도: Medium
- 문제: https://leetcode.com/problems/asteroid-collision

## 문제 설명

We are given an array `asteroids` of integers representing asteroids in a row. The indices of the asteroid in the array represent their relative position in space.

For each asteroid, the absolute value represents its size, and the sign represents its direction (positive meaning right, negative meaning left). Each asteroid moves at the same speed.

Find out the state of the asteroids after all collisions. If two asteroids meet, the smaller one will explode. If both are the same size, both will explode. Two asteroids moving in the same direction will never meet.

<strong>Example 1:</strong>

```
Input:asteroids = [5, 10, -5]Output: [5,10]
Explanation: The 10 and -5 collide resulting in 10. The 5 and 10 never collide.
```

<strong>Example 2:</strong>

```
Input:asteroids = [8, -8]Output: []
Explanation: The 8 and -8 collide exploding each other.
```

<strong>Example 3:</strong>

```
Input:asteroids = [10, 2, -5]Output: [10]
Explanation: The 2 and -5 collide resulting in -5. The 10 and -5 collide resulting in 10.
```

<strong>Example 4:</strong>

```
Input: asteroids = [3,5,-6,2,-1,4]​​​​​​​
Output: [-6,2,4]
Explanation: The asteroid -6 makes the asteroid 3 and 5 explode, and then continues going left. On the other side, the asteroid 2 destroys -1. Since 2 and 4 are both moving right, they never collide.
```

<strong>Constraints:</strong>

- `2 <= asteroids.length <= 104`
- `-1000 <= asteroids[i] <= 1000`
- `asteroids[i] != 0`

출처: LeetCode, https://leetcode.com/problems/asteroid-collision
