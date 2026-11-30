# 79. Word Search

- 플랫폼: LeetCode
- 난이도: Medium
- 문제: https://leetcode.com/problems/word-search

## 문제 설명

Given an `m x n` grid of characters `board` and a string `word`, return `true` <em>if</em> `word` <em>exists in the grid</em>.

The word can be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may not be used more than once.

<strong>Example 1:</strong>

![](https://assets.leetcode.com/uploads/2020/11/04/word2.jpg)

```
Input:board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]word = "ABCCED"Output: true
```

<strong>Example 2:</strong>

![](https://assets.leetcode.com/uploads/2020/11/04/word-1.jpg)

```
Input:board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]word = "SEE"Output: true
```

<strong>Example 3:</strong>

![](https://assets.leetcode.com/uploads/2020/10/15/word3.jpg)

```
Input:board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]word = "ABCB"Output: false
```

<strong>Constraints:</strong>

- `m == board.length`
- `n = board[i].length`
- `1 <= m, n <= 6`
- `1 <= word.length <= 15`
- `board` and `word` consists of only lowercase and uppercase English letters.

<strong>Follow up:</strong> Could you use search pruning to make your solution faster with a larger `board`?

출처: LeetCode, https://leetcode.com/problems/word-search
