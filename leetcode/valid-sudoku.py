class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rowHash, colHash, boxHash = {}, {}, {}

        for idx in range(9):
            rowHash[idx] = set()
            colHash[idx] = set()
        
        for idx in range(3):
            for jdx in range(3):
                boxHash[(idx, jdx)] = set()
        
        for row in range(9):
            for col in range(9):
                if (board[row][col] == "."):
                    continue

                if ((board[row][col] in rowHash[row]) or 
                    (board[row][col] in colHash[col]) or 
                    (board[row][col] in boxHash[(row // 3, col // 3)])):
                    return False
                
                rowHash[row].add(board[row][col])
                colHash[col].add(board[row][col])
                boxHash[(row // 3, col // 3)].add(board[row][col])
        
        return True