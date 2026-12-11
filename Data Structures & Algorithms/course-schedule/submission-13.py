class Solution:
    # def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # inDegreeMap = {}

        # for crs, pre in prerequisites:
        #     if crs not in inDegreeMap:
        #         inDegreeMap[crs] = 1
        #     else:
        #         inDegreeMap[crs] = inDegreeMap[crs] + 1

    
        # def bfs(noPreReqNodes):
        #     q = collections.deque()

        #     for node in noPreReqNodes:
        #         q.append(node)

        #     while q:
        #         currPre = q.popleft()
        #         courses = []

        #         for crs, pre in prerequisites:
        #             if pre == currPre:
        #                 courses.append(crs)

        #         for course in courses:
        #             inDegreeMap[crs] = inDegreeMap[crs] - 1

        #             if inDegreeMap[crs] == 0:
        #                 q.append(crs)
        #                 val = inDegreeMap.pop(crs)


        # noPreReqNodes = []
        # for crs, pre in prerequisites:
        #     if crs not in inDegreeMap:
        #         noPreReqNodes.append(crs)
        #     if pre not in inDegreeMap:
        #         noPreReqNodes.append(pre)

        # bfs(noPreReqNodes)

        # if not inDegreeMap:
        #     return True

        # return False

    # def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
    #     # prereq adjacency map
    #     preMap = {i:[] for i in range(numCourses)}
    #     for crs, pre in prerequisites:
    #         preMap[crs].append(pre)

    #     visitSet = set()

    #     def dfs(crs):
    #         if crs in visitSet:
    #             return False
    #         if preMap[crs] == []:
    #             return True

    #         visitSet.add(crs)
    #         for pre in preMap[crs]:
    #             if dfs(pre) == False:
    #                 return False

    #         visitSet.remove(crs)
    #         preMap[crs] = []
    #         return True

    #     for crs in range(numCourses):
    #         if dfs(crs) == False:
    #             return False

    #     return True

    # Greg Hogg's method
    # Key idea is you want to detect cycles in the graph. Since if there is a cycle of
    # prereqs, not possible to take any of those courses
    # Start by creating an adjacency map. This is just a map that maps the adjacent nodes of
    # each node to that node in map format.
    # so {course1: [prereq1, prereq2], course2: ...}
    # Then you want to maintain the state of each node. Each node can be in either of 3 states,
    # UNVISITED, VISITING, and VISITED. Since all courses are numbered from 0 to numCourses-1,
    # create a list "states" that initializes to [UNVISITED] * numcourses 
    # Then you will iterate through all courses from 0 to numcourses. For each course, run DFS
    # The DFS checks if that course is visited -> return True, already accounted for. If VISITING ->
    # return False, cycle found. Else it's unvisited so set that course to VISITING now and then
    # run DFS on all that courses neighbors using the adjacency map.
    # So only time you return False is when you find a cycle which makes it impossible to take all
    # courses
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = defaultdict(list)

        for course, prereq in prerequisites:
            preMap[course].append(prereq)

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
            return True
            

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True













