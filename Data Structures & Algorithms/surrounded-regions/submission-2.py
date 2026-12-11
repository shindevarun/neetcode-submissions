# DFS Approach
# Key: Reverse the way you think!
# The problem asks to capture surrounded regions. This is the same as capture everything EXCEPT unsurrounded
# regions!
# You know that unsurrounded regions can only occur on the boarder of the board. So what you can do is first
# do a dfs on every node on the boarded of the board and change any O's you discover through this to "T"
# (or any other temporary variable)
# So now you have marked all the unsurrounded regions
# Then all that is left to do is do a pass of the entire board and flip any remaining O's to X's (since you
# know these remaining O's must be surrounded) and flip any remaining T's back to O's
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])

        def dfs(row, col):
            if (
                row < 0
                or col < 0
                or row >= rows
                or col >= cols
                or board[row][col] != "O"
            ):
                return
            
            board[row][col] = "T"
            dfs(row+1, col)
            dfs(row-1, col)
            dfs(row, col+1)
            dfs(row, col-1)

        for row in range(rows):
            dfs(row, 0)
            dfs(row, cols-1)

        
        for col in range(cols):
            dfs(0, col)
            dfs(rows-1, col)

        
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == "O":
                    board[row][col] = "X"
                elif board[row][col] == "T":
                    board[row][col] = "O"

        

        