# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        """inorder_map={}
        for i,value in enumerate(inorder):
            inorder_map[value]=i
        def build(preorder,inorder):
            if not preorder or not inorder:
                return None
            root_val=preorder[0]
            mid=inorder_map[root_val]
            root=TreeNode(root_val)
            root.left=build(preorder[1:mid+1],inorder[:mid])
            root.right=build(preorder[mid+1:],inorder[mid+1:])
            return root
        return build(preorder,inorder)"""
        inorder_map={}
        for i ,value in enumerate(inorder):
            inorder_map[value]=i
        pre_index=0
        def build(start,end):
            nonlocal pre_index
            if start>end:
                return None
            root_val=preorder[pre_index]
            pre_index+=1
            root=TreeNode(root_val)
            mid=inorder_map[root_val]
            root.left=build(start,mid-1)
            root.right=build(mid+1,end)
            return root
        return build(0,len(inorder)-1)

        