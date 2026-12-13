class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        seen = set()
        res = []
        subset = []
        def dfs(i, cur, total):
            if total > target:
                return
            if total == target:
                
                res.append(subset.copy())
                return
            
            if i >= len(nums):
                return
            
            subset.append(nums[i])
            dfs(i, subset, total + nums[i])
            subset.pop()
            dfs(i+1, subset, total)
        
        dfs(0, subset, 0)
        return res
