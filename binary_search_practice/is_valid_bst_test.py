from binary_search_tree import BinarySearchTree
from tree_node import TreeNode

# Test 1: Empty tree
bst = BinarySearchTree()
print(bst.is_valid_bst())  # Expected: True

print("----------------------")

# Test 2: Single-node tree
bst = BinarySearchTree()
bst.insert(8)
print(bst.is_valid_bst())  # Expected: True

print("----------------------")

# Test 3: Valid balanced BST
bst = BinarySearchTree()
for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    bst.insert(value)
print(bst.is_valid_bst())  # Expected: True

print("----------------------")

# Test 4: Valid right-skewed BST
bst = BinarySearchTree()
for value in [1, 2, 3, 4, 5]:
    bst.insert(value)
print(bst.is_valid_bst())  # Expected: True

print("----------------------")

# Test 5: Valid left-skewed BST
bst = BinarySearchTree()
for value in [5, 4, 3, 2, 1]:
    bst.insert(value)
print(bst.is_valid_bst())  # Expected: True

print("----------------------")

# Test 6: Invalid left child (greater than parent)
bst = BinarySearchTree()
bst.root = TreeNode(8)
bst.root.left = TreeNode(10)
print(bst.is_valid_bst())  # Expected: False

print("----------------------")

# Test 7: Invalid right child (smaller than parent)
bst = BinarySearchTree()
bst.root = TreeNode(8)
bst.root.right = TreeNode(3)
print(bst.is_valid_bst())  # Expected: False

print("----------------------")

# Test 8: Invalid deeper descendant in left subtree
bst = BinarySearchTree()
bst.root = TreeNode(8)
bst.root.left = TreeNode(3)
bst.root.right = TreeNode(10)
bst.root.left.right = TreeNode(9)
print(bst.is_valid_bst())  # Expected: False

print("----------------------")

# Test 9: Invalid deeper descendant in right subtree
bst = BinarySearchTree()
bst.root = TreeNode(8)
bst.root.left = TreeNode(3)
bst.root.right = TreeNode(10)
bst.root.right.left = TreeNode(6)
print(bst.is_valid_bst())  # Expected: False

print("----------------------")

# Test 10: Duplicate value
bst = BinarySearchTree()
bst.root = TreeNode(8)
bst.root.left = TreeNode(8)
print(bst.is_valid_bst())  # Expected: False
