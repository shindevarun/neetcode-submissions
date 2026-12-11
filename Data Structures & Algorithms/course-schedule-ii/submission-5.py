# Same stuff as part 1. Only difference is that once you finish visiting a node (change the state
# to visited), append it to a list res that keeps track of prereq order
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # adjacency map
        # preMap = {c:[] for c in range(numCourses)}
        # for crs, pre in prerequisites:
        #     preMap[crs].append(pre)


        # output = []
        # cycle = set()
        # visited = set()

        # def dfs(crs):
        #     if crs in cycle:
        #         return False
        #     if crs in visited:
        #         return True

        #     cycle.add(crs)
        #     for pre in preMap[crs]:
        #         if not dfs(pre): return False

        #     cycle.remove(crs)
        #     visited.add(crs)
        #     output.append(crs)

        #     return True

        
        # for crs in range(numCourses):
        #     if not dfs(crs): return []

        # return output

        preMap = defaultdict(list)

        for course, prereq in prerequisites:
            preMap[course].append(prereq)

        res = []

        UNVISITED = 0
        VISITING = 1
        VISITED = 2
        states = [UNVISITED] * numCourses

        def dfs(curr):
            currState = states[curr]

            if currState == VISITED: 
                return True
            elif currState == VISITING: 
                return False

            states[curr] = VISITING
            
            for neighbor in preMap[curr]:
                if not dfs(neighbor):
                    return False

            states[curr] = VISITED
            res.append(curr)
            return True


        for i in range(numCourses):
            if not dfs(i):
                return []

        return res