class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        
        seen = set()
        res = 1
        l = 0
        
        for r in range(len(s)):
            if s[r] not in seen:
                res = max(res, r-l + 1)
            else:
                while s[r] in seen:
                    seen.remove(s[l])
                    l += 1
            
            seen.add(s[r])
        
        return res

