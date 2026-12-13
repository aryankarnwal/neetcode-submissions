"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        node_map = {} #k: val , v: node object

        def dfs(node):
            if node.val in node_map:
                return node_map[node.val]
            deep_node = Node(val = node.val)
            node_map[node.val] = deep_node

            for neighbor in node.neighbors:
                deep_node.neighbors.append(dfs(neighbor))
            return deep_node
        
        return dfs(node)

