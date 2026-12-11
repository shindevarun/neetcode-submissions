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