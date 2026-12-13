# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        # preorder goes root, left, right; inorder left root right
        self.pre = 0
        idx = {v: i for i, v in enumerate(inorder)}
        def recursive_build(low, high):
            if low > high:
                return None
            root = TreeNode(preorder[self.pre])
            self.pre += 1
            mid = idx[root.val]
            root.left = recursive_build(low, mid-1)
            root.right = recursive_build(mid+1, high)
            return root
        root = recursive_build(0, len(inorder)-1)
        return root
