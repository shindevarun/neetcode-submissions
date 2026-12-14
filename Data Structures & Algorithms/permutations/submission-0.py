class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res, subset = [], []

        def backtrack():
            if len(subset) == n:
                res.append(subset[:])
                return

            for i in nums:
                if i not in subset:
                    subset.append(i)
                    backtrack()
                    subset.pop()

        backtrack()
        return res