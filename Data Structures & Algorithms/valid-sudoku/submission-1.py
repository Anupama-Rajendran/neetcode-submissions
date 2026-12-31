from collections import Counter
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        isRowValid = False
        isColumnValid = False
        isGridValid = False
        grid = [[] for _ in range(9)]
        col = [[] for _ in range(9)]
        for i in range(9):
            freqrow = []
            for j in range(9):
                if board[i][j] in freqrow and board[i][j]!=".":
                    isRowValid = False
                    return False
                freqrow.append(board[i][j])
                isRowValid =  True
                col[i].append(board[j][i])
                g_no = (i//3)*3+(j//3)
                grid[g_no].append(board[i][j])

        if(isRowValid is True):
            for i in range(9):
                freqgrid=[]
                freqcol = []
                for j in range(9):
                    if (grid[i][j] in freqgrid and grid[i][j]!=".") or (col[i][j] in freqcol and col[i][j]!="." ):
                        isValid = False
                        return False
                    freqgrid.append(grid[i][j])
                    freqcol.append(col[i][j])
                    isValid = True
            return isValid
        
        


