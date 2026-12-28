class Solution:
    def buildTree(
        self,
        preorder: List[int],
        inorder: List[int]
    ) -> Optional[TreeNode]:

        if not preorder:
            return None

        root_val = preorder[0]

        root_index = inorder.index(root_val)

        left = self.buildTree(
            preorder[1:root_index + 1],
            inorder[:root_index]
        )

        right = self.buildTree(
            preorder[root_index + 1:],
            inorder[root_index + 1:]
        )

        return TreeNode(root_val, left, right)