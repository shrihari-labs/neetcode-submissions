class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.count = 0        # fix 1: reset for every call, accessed through self
        self.result = None    # fix 7: shared place to store the answer

        def inorder(node):
            if node is None or self.result is not None:   # fix 6: base case (and stop early once found)
                return

            inorder(node.left)                 # phase 1: finish the left side first (fix 4)

            self.count += 1                    # phase 2: count every node (fix 3)
            if self.count == k:
                self.result = node.val
                return

            inorder(node.right)                # phase 3: then the right side, not elif (fix 5)

        inorder(root)
        return self.result