"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew = {}

        def dfs(node: Optional['None']) -> None:
            if not node:
                return
            if node in oldToNew:
                return
            
            oldToNew[node] = Node(node.val)
            for neighbor in node.neighbors:
                dfs(neighbor)
                oldToNew[node].neighbors.append(oldToNew[neighbor])

        dfs(node)
        return oldToNew.get(node, None)
