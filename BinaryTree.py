class TreeNode:
    def __init__(self, title):
        self.title = title
        self.left = None
        self.right = None

class BookTree:
    def __init__(self):
        self.root = None

    def insert(self, title):
        self.root = self._insert_recursive(self.root, title)

    def _insert_recursive(self, node, title):
        if not node:
            return TreeNode(title)
        if title < node.title:
            node.left = self._insert_recursive(node.left, title)
        else:
            node.right = self._insert_recursive(node.right, title)
        return node

    def inorder(self):
        return self._inorder(self.root, [])

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.title)
            self._inorder(node.right, result)
        return result
