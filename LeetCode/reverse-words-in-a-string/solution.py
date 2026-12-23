class Solution:
    def reverseWords(self, s: str) -> str:
        arr = list(filter(None, s.split(' ')))

        return " ".join(reversed(arr))
