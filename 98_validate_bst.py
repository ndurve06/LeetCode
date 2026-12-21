# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root) -> bool:
        def checker(node, low, high):
            if not node:
                return True
            if not (low < node.val < high):
                return False
            return checker(node.left, low, node.val) and checker(node.right, node.val, high)

        return checker(root, float(-inf), float(inf))

#runtime: 1ms, beats 66.59%
#memory: 22.03MB, beats 20.53%