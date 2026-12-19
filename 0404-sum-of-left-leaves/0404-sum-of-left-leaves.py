# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:

        if root is None:
            return 0

        if root.left and root.left.left is None and root.left.right is None:
            x = root.left.val
        else:
            x = self.sumOfLeftLeaves(root.left)

        y = self.sumOfLeftLeaves(root.right)

        return x + y