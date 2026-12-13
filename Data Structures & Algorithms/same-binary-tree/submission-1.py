# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        res = True

        def dfs(tree1, tree2):
            nonlocal res
            if not tree1 or not tree2:
                if not tree1 and not tree2:
                    return
                else:
                    res = False
                    return
            if tree1.val != tree2.val:
                res = False 
            
            dfs(tree1.left, tree2.left)
            dfs(tree1.right, tree2.right)
        
        dfs(p, q)
        return res
            

               