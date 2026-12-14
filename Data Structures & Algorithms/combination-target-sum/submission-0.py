class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, subset = [], []
        n = len(nums)

        def backtrack(i, currSum):
            if currSum == target:
                res.append(subset[:])
                return

            if i == n:
                return

            if currSum > target:
                return

            # dont include nums[i] anymore
            backtrack(i+1, currSum)

            # include nums[i] again
            subset.append(nums[i])
            backtrack(i, currSum + nums[i])
            subset.pop()

        backtrack(0, 0)

        return res
