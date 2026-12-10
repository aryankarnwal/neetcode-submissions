class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        def recurse(cur, i):
            if i == len(nums):
                res.append(subset.copy())
                return
            
            subset.append(nums[i])
            recurse(subset, i+1)
            subset.pop()
            recurse(subset, i+1)
            
            
        recurse([], 0)
        return res

