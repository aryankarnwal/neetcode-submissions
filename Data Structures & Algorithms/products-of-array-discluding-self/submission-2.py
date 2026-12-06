from collections import deque
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        suffix = deque()
        pre = 1
        suf = 1
        for i in range(len(nums)):
            prefix.append(pre)
            pre *= nums[i]
        
        for i in range(len(nums)-1, -1, -1):
            suffix.appendleft(suf)
            suf *= nums[i]
        
        res = []

        for i in range(len(nums)):
            res.append(prefix[i] * suffix[i])
        
        return res
