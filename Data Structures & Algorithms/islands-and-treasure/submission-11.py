class Solution:
    # Standard BFS. At each treasure and expand outward through entire graph in a way that you consider only valid neighbors.
    # Every time you expand out, you reassign that new node to 1 + previous distance.
    # Then when you repeat this with the next treasure, you do the exact same start from that treasure and reassign neighbor's values
    # if that distance from the current treasure is less than whatever value that valid node already has.
    # def islandsAndTreasure(self, grid: List[List[int]]) -> None:
    #     rows, cols = len(grid), len(grid[0])
    #     directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

    #     def bfs(row, col):
    #         q = collections.deque()
    #         q.append((row, col))

    #         while q:
    #             row, col = q.popleft()
                
    #             for direction in directions:
    #                 new_row, new_col = row + direction[0], col + direction[1]

    #                 if (
    #                     new_row < 0
    #                     or new_row >= len(grid)
    #                     or new_col < 0
    #                     or new_col >= len(grid[0])
    #                     or grid[new_row][new_col] == -1
    #                     or grid[new_row][new_col] == 0
    #                 ):
    #                     continue
                      
    #                 new_val = 1 + grid[row][col]
    #                 if new_val < grid[new_row][new_col]:
    #                     grid[new_row][new_col] = new_val
    #                     q.append((new_row, new_col))

    #     for i in range(rows):
    #         for j in range(cols):
    #             if grid[i][j] == 0:
    #                 bfs(i, j)



    # Multi-Source BFS. Add both treasures to queue initially. Then expand out level by level from each treasure and update neighbors of both 
    # simulataneously where each level will have the same distance from the treasure
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # rows, cols = len(grid), len(grid[0])
        # directions = [[1,0], [0,1], [-1,0], [0,-1]]
        # treasures = []
        # INF = 2**31 - 1

        # for i in range(rows):
        #     for j in range(cols):
        #         if grid[i][j] == 0:
        #             treasures.append((i, j))

        # def bfs(treasures):
        #     q = collections.deque()
        #     for treasure in treasures:
        #         q.append(treasure)

        #     while q:
        #         level = len(q)

        #         for i in range(level):
        #             row, col = q.popleft()
        #             for direction in directions:
        #                 new_row, new_col = row + direction[0], col + direction[1]

        #                 if (
        #                     new_row < 0
        #                     or new_row >= len(grid)
        #                     or new_col < 0
        #                     or new_col >= len(grid[0])
        #                     or grid[new_row][new_col] != INF
        #                 ) :
        #                     continue

        #                 grid[new_row][new_col] = grid[row][col] + 1
        #                 q.append((new_row, new_col))

        # bfs(treasures)

        rows, cols = len(grid), len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        treasures = []
        INF = 2**31 - 1

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    treasures.append((row, col))

        def bfs(treasures):
            q = collections.deque()
            for treasure in treasures:
                q.append(treasure)

            while q:
                level = len(q)

                for i in range(level):
                    row, col = q.popleft()
                    for direction in directions:
                        new_row, new_col = row + direction[0], col + direction[1]

                        if (
                            new_row < 0
                            or new_col < 0
                            or new_row >= len(grid)
                            or new_col >= len(grid[0])
                            or grid[new_row][new_col] != INF
                        ):
                            continue

                        grid[new_row][new_col] = grid[row][col] + 1
                        q.append((new_row, new_col))

        bfs(treasures)


    