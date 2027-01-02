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

    def depth_helper(self, node: TreeNode):
        if node is None:
            return 0

        left_total = self.depth_helper(node.left)
        right_total = self.depth_helper(node.right)

        return 1 + max(left_total, right_total)

    def max_depth(self):
        pointer = self.root

        maximum = 0

        if pointer is None:
            return maximum

        maximum = self.depth_helper(pointer)

        return maximum

    def is_valid_tree_2(self, node: TreeNode, parents, direction, root_side):
        if node is None:
            return True

        # print(f"this node value is {node.value}")

        # print(f"the root side is {root_side}")

        # print(f"its parents are {parents}")

        is_valid_left = self.is_valid_tree_2(
            node.left,
            parents + [node.value],
            "left",
            "left" if direction is None else root_side,
        )
        is_valid_right = self.is_valid_tree_2(
            node.right,
            parents + [node.value],
            "right",
            "right" if direction is None else root_side,
        )

        if direction is None and is_valid_left and is_valid_right:
            return True
        if len(parents) > 1 and root_side == "left" and node.value >= parents[0]:
            return False
        if len(parents) > 1 and root_side == "right" and node.value <= parents[0]:
            return False

        if (
            direction == "left"
            and node.value < parents[-1]
            and is_valid_left
            and is_valid_right
        ):
            return True

        if (
            direction == "right"
            and node.value > parents[-1]
            and is_valid_left
            and is_valid_right
        ):
            return True

        return False

    # def is_valid_bst(self):
    #     if self.root is None:
    #         return True
    #     return self.is_valid_tree_2(self.root, [], None, None)

    def is_valid_tree(self, node: TreeNode, floor, ceiling):
        if node is None:
            return True

        print(f"this node value is {node.value}")

        print(f"floor: {floor} nd ceiling: {ceiling}")

        is_valid_left = self.is_valid_tree(
            node.left,
            floor,
            node.value if ceiling is None else min(ceiling, node.value),
        )
        is_valid_right = self.is_valid_tree(
            node.right, node.value if floor is None else max(floor, node.value), ceiling
        )

        if is_valid_left and is_valid_right:
            if floor is None and ceiling is None:
                return True
            if floor is None:
                return node.value < ceiling
            if ceiling is None:
                return node.value > floor

            return node.value > floor and node.value < ceiling

        return False

    def is_valid_bst(self):
        if self.root is None:
            return True
        return self.is_valid_tree(self.root, None, None)

    def lca(self, node: TreeNode, p, q):

        if node is None:
            return node

        this_val = node.value

        if p < this_val and q < this_val:
            return self.lca(node.left, p, q)
        if p > this_val and q > this_val:
            return self.lca(node.right, p, q)
        if (this_val > p and this_val < q) or (this_val > q and this_val < p):
            return this_val
        if (this_val == p) or (this_val == q):
            return this_val

    def lowest_common_ancestor(self, p, q):

        if self.root is None:
            return None
        return self.lca(self.root, p, q)

    def min_drill(self, node: TreeNode):
        if node.left is None:
            return node.value
        return self.min_drill(node.left)

    def find_min(self):
        if self.root is None:
            return None
        return self.min_drill(self.root)

    def max_drill(self, node: TreeNode):
        if node.right is None:
            return node.value
        return self.max_drill(node.right)

    def find_max(self):
        if self.root is None:
            return None
        return self.max_drill(self.root)
