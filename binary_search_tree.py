from tree_node import TreeNode


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new = TreeNode(value)

        inserted = False
        pointer = self.root
        if pointer is None:
            self.root = new
            return
        while not inserted:
            if value == pointer.value:
                inserted = True
                break
            elif value < pointer.value:
                if pointer.left is None:
                    pointer.left = new
                    inserted = True
                    break
                else:
                    pointer = pointer.left
            elif value > pointer.value:
                if pointer.right is None:
                    pointer.right = new
                    inserted = True
                    break
                else:
                    pointer = pointer.right

    def search(self, value):

        found = False
        pointer = self.root
        if pointer is None:
            return False
        while not found:
            if value == pointer.value:
                return True
            elif value < pointer.value:
                if pointer.left is None:
                    return False
                else:
                    pointer = pointer.left
            elif value > pointer.value:
                if pointer.right is None:
                    return False
                else:
                    pointer = pointer.right

    def collect_inorder(self, node: TreeNode):
        if node.left is None and node.right is None:
            return [node.value]
        if node.left is None:
            return [node.value] + self.collect_inorder(node.right)
        if node.right is None:
            return self.collect_inorder(node.left) + [node.value]
        return (
            self.collect_inorder(node.left)
            + [node.value]
            + self.collect_inorder(node.right)
        )

    def inorder(self):
        pointer = self.root

        if pointer is None:
            return []

        return self.collect_inorder(pointer)
