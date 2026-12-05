class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_char = [0] * 26
        t_char = [0] * 26

        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            s_char[ord(s[i]) - ord('a')] += 1
            t_char[ord(t[i]) - ord('a')] += 1
        
        if s_char == t_char:
            return True
        
        return False
        