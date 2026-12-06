class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) == 0:
            return 0

        seen = set(nums)
        res = 1

        for i in nums:
            if i + 1 in seen:
                continue
            cur = 1
            j = i
            while j-1  in seen:
                cur += 1
                j -= 1
            res = max(cur, res)
            
        return res


            