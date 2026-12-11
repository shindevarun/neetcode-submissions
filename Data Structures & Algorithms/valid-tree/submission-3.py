# This is now an undirected graph! So we must use a slightly different technique
# Firstly, when making adjacency map, add both direction per pair. parent-> child 
# and also child -> parent
# Then have a set called visit that keeps track of the nodes which have been visited.
# DFS function will take current node and previous value.
# if curr is in visited, this node has already been visited so cycle detected, return False
# else we add the curr to visited. Then for all it's neighbors we run the DFS. This is same
# step as directed graph. Only difference is if the neighbor == prev, we skip this and continue
# since we know he undirecrted nature of the graph means 2 nodes are connected back and forth.
# we don't care about these "cycles"
# that's it. Lastly we return True after loop is done executing
# valid tree also means the graph is fully connected. So we also check if n == len(visit) at the
# very end before returning result
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not n:
            return False

        preMap = defaultdict(list)

        for parent, child in edges:
            preMap[parent].append(child)
            preMap[child].append(parent)

        visit = set()

        def dfs(curr, prev):
            if curr in visit:
                return False

            visit.add(curr)

            for child in preMap[curr]:
                if child == prev:
                    continue

                if not dfs(child, curr):
                    return False

            return True

        return dfs(0, -1) and n == len(visit)