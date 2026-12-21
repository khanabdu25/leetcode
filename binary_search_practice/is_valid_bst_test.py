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

print("----------------------")

# Test 11: Invalid value deep in left subtree (violates root boundary)
bst = BinarySearchTree()
bst.root = TreeNode(50)
bst.root.left = TreeNode(30)
bst.root.left.left = TreeNode(20)
bst.root.left.right = TreeNode(60)
print(bst.is_valid_bst())  # Expected: False

print("----------------------")

# Test 12: Invalid value deep in right subtree (violates root boundary)
bst = BinarySearchTree()
bst.root = TreeNode(50)
bst.root.right = TreeNode(70)
bst.root.right.left = TreeNode(40)
print(bst.is_valid_bst())  # Expected: False

print("----------------------")

# Test 13: Valid negative values
bst = BinarySearchTree()
for value in [0, -10, 10, -20, -5, 5, 20]:
    bst.insert(value)
print(bst.is_valid_bst())  # Expected: True

print("----------------------")

# Test 14: Invalid duplicate in deeper subtree
bst = BinarySearchTree()
bst.root = TreeNode(10)
bst.root.left = TreeNode(5)
bst.root.left.right = TreeNode(10)
print(bst.is_valid_bst())  # Expected: False

print("----------------------")

# Test 15: Valid tree with only left children
bst = BinarySearchTree()
bst.root = TreeNode(100)
bst.root.left = TreeNode(50)
bst.root.left.left = TreeNode(25)
bst.root.left.left.left = TreeNode(10)
print(bst.is_valid_bst())  # Expected: True

print("----------------------")

# Test 16: Valid tree with only right children
bst = BinarySearchTree()
bst.root = TreeNode(10)
bst.root.right = TreeNode(25)
bst.root.right.right = TreeNode(50)
bst.root.right.right.right = TreeNode(100)
print(bst.is_valid_bst())  # Expected: True

print("----------------------")

# Test 17: Invalid value below multiple ancestors
bst = BinarySearchTree()
bst.root = TreeNode(50)
bst.root.left = TreeNode(30)
bst.root.left.right = TreeNode(40)
bst.root.left.right.right = TreeNode(55)
print(bst.is_valid_bst())  # Expected: False

print("----------------------")

# Test 18: Valid tree with alternating branches
bst = BinarySearchTree()
for value in [50, 25, 75, 10, 40, 30, 45, 60, 90]:
    bst.insert(value)
print(bst.is_valid_bst())  # Expected: True

print("----------------------")

# Test 19: Invalid value in left subtree of right child
bst = BinarySearchTree()
bst.root = TreeNode(50)
bst.root.right = TreeNode(75)
bst.root.right.left = TreeNode(60)
bst.root.right.left.left = TreeNode(45)
print(bst.is_valid_bst())  # Expected: False

print("----------------------")

# Test 20: Invalid value in right subtree of left child
bst = BinarySearchTree()
bst.root = TreeNode(50)
bst.root.left = TreeNode(25)
bst.root.left.right = TreeNode(40)
bst.root.left.right.right = TreeNode(55)
print(bst.is_valid_bst())  # Expected: False
