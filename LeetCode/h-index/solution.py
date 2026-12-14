class Solution:
    def hIndex(self, citations: list[int]) -> int:
        # 내림차순 정렬
        citations.sort(reverse=True)

        m = 0
        for i in range(0, len(citations)):
            if (i+1) <= citations[i]:
                m = max(m, i+1)
            else:
                break
        
        return m
