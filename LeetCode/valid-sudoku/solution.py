class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        
        def row_check(row, target, targetCol) -> bool:
            for col in range(0, len(board[0])):
                if col == targetCol:
                    continue
                if board[row][col] == target:
                    return False
            return True
            
        def col_check(col, target, targetRow) -> bool:
            for row in range(0, len(board)):
                if row == targetRow:
                    continue
                if board[row][col] == target:
                    return False
            return True
        
        def square_check(row, col, target) -> bool:
            r = (row // 3) * 3
            c = (col // 3) * 3

            for i in range(0, 3):
                for j in range(0, 3):
                    x = r + i
                    y = c + j
                    if x == row and y == col:
                        continue
                    if target == board[x][y]:
                        return False
            return True



        for row in range(0, 9):
            for col in range(0, 9):
                target = board[row][col]
                if target == ".":
                    continue
                # 같은 가로 줄에 해당 숫자가 존재하는지
                a = row_check(row, target, col)
                # 같은 세로 줄에 해당 숫자가 존재하는지
                b = col_check(col, target, row)
                # 해당 칸이 속한 3x3 작은 정사각형 안에 다른 해당 수가 존재하는지
                c = square_check(row, col, target)

                print(target, row, col, a, b, c)
                if not (a and b and c):
                    return False
        
        return True
