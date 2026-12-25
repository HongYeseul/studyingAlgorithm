class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        idx_f = 0
        idx_s = 0
        result = []

        while idx_f < len(firstList) and idx_s < len(secondList):

            while firstList[idx_f][1] >= secondList[idx_s][0]:

                x = max(firstList[idx_f][0], secondList[idx_s][0])
                y = min(firstList[idx_f][1], secondList[idx_s][1])

                if x <= y:
                    result.append([x, y])

                # first가 먼저 끝나면 second는 +1 하지않음
                if firstList[idx_f][1] < secondList[idx_s][1]:
                    break
                else:
                    idx_s += 1
                if idx_f >= len(firstList) or idx_s >= len(secondList):
                    break

            idx_f += 1
        
        return result
