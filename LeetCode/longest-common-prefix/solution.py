class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        arr = []
        arr_len = float('inf')

        for x in strs:
            arr.append(list(x))
            arr_len = min(len(x), arr_len)
        
        result = []
        for i in range(0, arr_len):
            r = True
            target = arr[0][i]
            for j in range(0, len(strs)):
                if target != arr[j][i]:
                    r = False
            if r == True:
                result.append(target)
            else:
                return "".join(result)
        
        return "".join(result)
