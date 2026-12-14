# Recursive backtracking solution:
# The trickiness comes from the fact that each value can be used an infinite amount of times
# and you can have infinite number of solutions.
# Brute force would be to create a tree where for each value, the next level is that value + every other value
# on a seperate branch. Ex: for [2, 3, 6, 7], level one is you include [2]. Level 2 is [2,2], [2,3], [2,6], [2,7].
# Then for each of these, you repeat the exact same thing. Then once done with this, do it all over again starting
# with [3] then [6] then [7].
# There will be a ton of duplicate answers that work in here though

# So alternate approach. Use the "include nums[i] or don't include nums[i]" idea. But instead, if you don't include
# nums[i], you can never include nums[i] every again in that branch form then onwards. This makes duplicates
# impossible.
# There are 3 base cases in this approach.
# 1) if currSum == target. If sum of sublist == target, res.append copy of sublist and return
# 2) if i == n. This means you have exhaused all options. return
# 3) if currSum > target. Since each value can be used an infinite number of times, each branch can go on for
# infinitely long if we keep using that value. So to address this, if the currSum becomes greater than target,
# we can just return. Going another level in means increasing the sum even more which won't help. 
# Apart from those base cases, the rest is almost the same recursive backtracking solution.
# If you choose to not include nums[i], call backtrack(i+1, currSum) <- currSum is unchanged
# If you choose to include nums[i], add it to sol, backtrack on (i+1, currSum + nums[i]), and then pop from sol
# when done with that recursive call
# that's it. call backtrack on the first index with currSum = 0 and return res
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
