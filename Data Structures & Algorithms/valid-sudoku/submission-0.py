class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        for row in board:
            emptyCount = 0
            for num in row:
                if num == ".":
                    emptyCount+=1
            if emptyCount > 0:
                if len(set(row))+emptyCount-1 < 9:
                    return False
            else:
                if len(set(row)) < 9:
                    return False
        
        # check columns
        for i in range(0,9):
            column = []
            for j in range(0,9):
                column.append(board[j][i])
            emptyCount = 0
            for num in column:
                if num == ".":
                    emptyCount+=1
            if emptyCount > 0:
                if len(set(column))+emptyCount-1 < 9:
                    return False
            else:
                if len(set(column)) < 9:
                    return False
        
        # check squares
        centers = [1,4,7]
        for i in centers:
            for j in centers:
                squareVals = []
                for k in range(-1,2):
                    for l in range(-1,2):
                        squareVals.append(board[i+k][j+l])
                emptyCount = 0
                for num in squareVals:
                    if num == ".":
                        emptyCount+=1
                if emptyCount > 0:
                    if len(set(squareVals))+emptyCount-1 < 9:
                        return False
                else:
                    if len(set(squareVals)) < 9:
                        return False
        return True

