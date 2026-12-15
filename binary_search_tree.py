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

    def collect_inorder(self, node: TreeNode, result):
        if node.left is None and node.right is None:
            result.append(node.value)
        elif node.left is None:
            result.append(node.value)
            self.collect_inorder(node.right, result)
        elif node.right is None:
            self.collect_inorder(node.left, result)
            result.append(node.value)

        else:
            self.collect_inorder(node.left, result)
            result.append(node.value)
            self.collect_inorder(node.right, result)

    def inorder(self):
        pointer = self.root

        result = []

        if pointer is None:
            return result

        self.collect_inorder(pointer, result)

        return result

    def collect_preorder(self, node: TreeNode, result):
        if node.left is None and node.right is None:
            result.append(node.value)
        elif node.left is None:
            result.append(node.value)
            self.collect_preorder(node.right, result)
        elif node.right is None:
            result.append(node.value)
            self.collect_preorder(node.left, result)
        else:
            result.append(node.value)
            self.collect_preorder(node.left, result)
            self.collect_preorder(node.right, result)

    def preorder(self):
        pointer = self.root

        result = []

        if pointer is None:
            return result

        self.collect_preorder(pointer, result)

        return result

    def collect_postorder(self, node: TreeNode, result):
        if node is None:
            return

        self.collect_postorder(node.left, result)
        self.collect_postorder(node.right, result)
        result.append(node.value)

    def postorder(self):
        pointer = self.root

        result = []

        if pointer is None:
            return result

        self.collect_postorder(pointer, result)

        return result

    def inorder_depth(self, node: TreeNode, maximum):
        if node is None:
            return 0

        addend = 1 / 2**maximum

        return (
            addend
            + self.inorder_depth(node.left, maximum + 1)
            + self.inorder_depth(node.right, maximum + 1)
        )

    def inorder_depth_2(self, node: TreeNode):
        if node is None:
            return 0

        left_total = self.inorder_depth_2(node.left)
        right_total = self.inorder_depth_2(node.right)

        return 1 + max(left_total, right_total)

    def max_depth(self):
        pointer = self.root

        maximum = 0

        if pointer is None:
            return maximum

        maximum = self.inorder_depth_2(pointer)

        return maximum
