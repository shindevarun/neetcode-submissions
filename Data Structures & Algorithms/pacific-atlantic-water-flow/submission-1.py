# DFS Approach:
# Brute Force: Brute force would be to start from every element in matrix and do 2 
# DFS, one to see if it can reach pacific and if it can reach atlantic

# Key Idea: Start on the edges instead and work inwards. Start from the top edge 
# which you know touches pacific. Do dfs on each of these to find all the nodes that can be visited
# from here. That means all nodes within bounds in the 4 directions that are of equal or 
# higher height. Each time you find a new one of these, add them to a visited set that keep
# tracks of what you can visit from the pacific.
# Do this for the bottom edge too and this will be for the atlantic.
# Then do it for the left edge which will be pacific again
# Lastly from the right edge which will be the atlantic
# The dfs function takes in the row, col, previous height, and which visited set you are doing 
# (pac/atl)
# Lastly, after this whole process is done, find all nodes that are present in both the atl and pac
# sets but iterating through whole matrix one last time
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])

        pac, atl = set(), set()

        def dfs(row, col, visited, prevHeight):
            # check if within bounds, higher than the previous height, and unvisited
            # if not return back
            if (
                row < 0
                or col < 0
                or row >= rows
                or col >= cols
                or (row, col) in visited
                or heights[row][col] < prevHeight
            ):
                return
            
            # else found new valid node
            visited.add((row, col))
            dfs(row+1, col, visited, heights[row][col])
            dfs(row-1, col, visited, heights[row][col])
            dfs(row, col+1, visited, heights[row][col])
            dfs(row, col-1, visited, heights[row][col])

        # check top row (can be visited from pac) and bottom row (can be visited from atl)
        for col in range(cols):
            dfs(0, col, pac, heights[0][col])
            dfs(rows-1, col, atl, heights[rows-1][col])

        # check left col (can be visited from pac) and right col (can be visited from atl)
        for row in range(rows):
            dfs(row, 0, pac, heights[row][0])
            dfs(row, cols-1, atl, heights[row][cols-1])

        # lastly check which nodes are present in both pac and atl sets
        res = []
        for row in range(rows):
            for col in range(cols):
                if (row, col) in pac and (row, col) in atl:
                    res.append([row, col])

        return res