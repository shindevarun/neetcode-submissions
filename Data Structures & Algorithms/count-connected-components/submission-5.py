# Neetcode approach is to solve this using Unionfind, Unionfind was made for exactly these kinds of problems
# My approach is to just use DFS
# First create undirected adjacency list
# also maintain variables to track count of components and a visited set
# Idea is this, you will iterate from 0 to n-1 since there are n nodes and run dfs every time you encounter node
# that is not in visited. This is the start of a new component
# When running dfs, you will add that current node to visited and try running dfs for all of that node's neighbors
# if the neighbor hasn't already been visited
# That's it. You update count everytime you run that initial dfs call when iterating from node 0 to node n-1
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges:
            return 0

        adj = defaultdict(list)

        for parent, child in edges:
            adj[parent].append(child)
            adj[child].append(parent)

        count = 0
        visited = set()

        def dfs(curr):
            visited.add(curr)

            for neighbor in adj[curr]:
                if neighbor not in visited:
                    dfs(neighbor)

        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1

        return count

