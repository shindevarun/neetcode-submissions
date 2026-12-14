# Confused about the while condition on this one. This solution is from neetcode.
# Understand rest of the problem but not the i pointer update logic when not including
# current value
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res, subset = [], []
        n = len(nums)

        def backtrack(i):
            print(subset)
            if i == n:
                res.append(subset[:])
                return

            # include nums[i]
            subset.append(nums[i])
            backtrack(i+1)
            subset.pop()

            # don't include current value
            while (i+1) < n and nums[i] == nums[i+1]:
                i += 1
            backtrack(i+1)
        
        backtrack(0)
        return res





    