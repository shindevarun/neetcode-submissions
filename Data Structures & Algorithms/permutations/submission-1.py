# When we were getting all subsets, we wanted to see if we add nums[i] or we don't.
# In this case for permuations, we will always add something at every level. And tree will not
# be binary. This is because at every level, we can create a branch for ANY of the remaining
# values in nums. That's key. So if nums was [1, 2, 3, 4], and say we start with [1], the next
# level can be [1,2] or [1,3] or [1,4]. 3 possible paths. notice we don't include [1,1] bc
# permutations can't have same index used multiple times.
# The base case is to check if len(sublist) == len(nums). If so we have a valid permuation
# so we add to res and return.
# Else, we can run a for loop over values of n we will can create next level of branch
# for all the nums[i] that are NOT already in subset. So this prevents same index being 
# used infinte number of times. 
# Everything inside this nested condition is still the same as always, first append nums[i]
# to subset, backtrack(), and pop from subset once you return from recursive bactrack call.
# That's it. This backtrack function takes no arguments.
# O(n!) time complexity since for a list of size n, there are n! valid permuations and 
# O(n) space complexity since for a list of size n, there are n levels in the tree which 
# contribute to added space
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