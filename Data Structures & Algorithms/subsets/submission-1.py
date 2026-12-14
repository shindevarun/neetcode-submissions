# Idea is to use recursive backtracking. 
# At each index in the list, you have 2 choices. Either use or don't use that 
# number in the subset. So you can imagine creating a tree that starts with 
# an empty list on the overall root. Then each level represents going forward
# one index in the list. Going left means not adding that list[i] to the sublist
# and going right means adding list[i] to the sublist. So you can run a dfs on
# this to get solution. The final list will be the leaves of this tree since all
# leaves must be at same height

# So solution is to have 2 lists, res and sol. res is what you return and sol is 
# the current subset. You will start dfs function on index 0. The base case is 
# when your index == size of input list. Then you have reached a leafnode. Your
# current sublist is one of the solution so add a COPY of the sublist to res.
# If not base case, you have 2 choices, either add the nums[i] to sublist or dont.
# Say first you don't. then you can just call backtrack(i+1) and don't need to do
# anything else. Then when you do, you will add nums[i] to sol. then dfs on (i+1).
# Then when that recursive call finishes, you want to sol.pop() to remove that
# last element you added to the sol.
# That's the whole algorithm
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res, sol = [], []
        
        def backtrack(i):
            if i == n:
                res.append(sol[:]) # append a copy of sol to res
                return

            # dont pick nums @ i
            backtrack(i+1)

            # pick nums @ i
            sol.append(nums[i])
            backtrack(i+1)
            sol.pop()

        backtrack(0)

        return res