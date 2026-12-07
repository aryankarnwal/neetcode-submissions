class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        corr = {'(':')', '{':'}', "[":"]"}

        for c in s:
            if c in corr.keys():
                stack.append(c)
            else:
                if len(stack) == 0:
                    return False
                last = stack.pop()
                if corr[last] != c:
                    return False
        
        if len(stack) != 0:
            return False
        
        return True