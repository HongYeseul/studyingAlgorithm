class Solution:
    def simplifyPath(self, path: str) -> str:
        arr = list(filter(None, path.split('/')))

        print(arr)
        result = []
        for x in arr:
            if x == "..":
                if len(result) > 0:
                    result.pop()
                else:
                    # 그자리 그대로
                    print()
            
            elif x == ".":
                # 그자리 그대로
                continue
            else:
                result.append(x)
        
        
        return "/" + "/".join(result)
