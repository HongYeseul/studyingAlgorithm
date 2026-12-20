# 1143. Longest Common Subsequence

- 플랫폼: LeetCode
- 난이도: Medium
- 문제: https://leetcode.com/problems/longest-common-subsequence

## 문제 설명

Given two strings `text1` and `text2`, return <em>the length of their longest <strong>common subsequence</strong>.</em> If there is no <strong>common subsequence</strong>, return `0`.

A <strong>subsequence</strong> of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.

- For example, `"ace"` is a subsequence of `"abcde"`.

A <strong>common subsequence</strong> of two strings is a subsequence that is common to both strings.

<strong>Example 1:</strong>

```
Input: text1 = "abcde", text2 = "ace" 
Output: 3  
Explanation: The longest common subsequence is "ace" and its length is 3.
```

<strong>Example 2:</strong>

```
Input: text1 = "abc", text2 = "abc"
Output: 3
Explanation: The longest common subsequence is "abc" and its length is 3.
```

<strong>Example 3:</strong>

```
Input: text1 = "abc", text2 = "def"
Output: 0
Explanation: There is no such common subsequence, so the result is 0.
```

<strong>Constraints:</strong>

- `1 <= text1.length, text2.length <= 1000`
- `text1` and `text2` consist of only lowercase English characters.

출처: LeetCode, https://leetcode.com/problems/longest-common-subsequence
