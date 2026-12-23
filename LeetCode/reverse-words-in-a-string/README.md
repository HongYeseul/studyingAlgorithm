# 151. Reverse Words in a String

- 플랫폼: LeetCode
- 난이도: Medium
- 문제: https://leetcode.com/problems/reverse-words-in-a-string

## 문제 설명

Given an input string `s`, reverse the order of the <strong>words</strong>.

A <strong>word</strong> is defined as a sequence of non-space characters. The <strong>words</strong> in `s` will be separated by at least one space.

Return <em>a string of the words in reverse order concatenated by a single space.</em>

<strong>Note</strong> that `s` may contain leading or trailing spaces or multiple spaces between two words. The returned string should only have a single space separating the words. Do not include any extra spaces.

<strong>Example 1:</strong>

```
Input: s = "the sky is blue"
Output: "blue is sky the"
```

<strong>Example 2:</strong>

```
Input: s = "  hello world  "
Output: "world hello"
Explanation: Your reversed string should not contain leading or trailing spaces.
```

<strong>Example 3:</strong>

```
Input: s = "a good   example"
Output: "example good a"
Explanation: You need to reduce multiple spaces between two words to a single space in the reversed string.
```

<strong>Constraints:</strong>

- `1 <= s.length <= 104`
- `s` contains English letters (upper-case and lower-case), digits, and spaces `' '`.
- There is <strong>at least one</strong> word in `s`.

<strong>Follow-up:</strong> If the string data type is mutable in your language, can you solve it <strong>in-place</strong> with `O(1)` extra space?

출처: LeetCode, https://leetcode.com/problems/reverse-words-in-a-string
