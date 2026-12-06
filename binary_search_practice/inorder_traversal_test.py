from binary_search_tree import BinarySearchTree

# Test 1: Empty tree
bst = BinarySearchTree()
print(bst.inorder())  # Expected: []

print("----------------------")

# Test 2: Single-node tree
bst = BinarySearchTree()
bst.insert(8)
print(bst.inorder())  # Expected: [8]

print("----------------------")

# Test 3: Original example
bst = BinarySearchTree()
for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    bst.insert(value)
print(bst.inorder())  # Expected: [1, 3, 4, 6, 7, 8, 10, 13, 14]

print("----------------------")

# Test 4: Already sorted insertion (right-skewed tree)
bst = BinarySearchTree()
for value in [1, 2, 3, 4, 5]:
    bst.insert(value)
print(bst.inorder())  # Expected: [1, 2, 3, 4, 5]

print("----------------------")

# Test 5: Reverse-sorted insertion (left-skewed tree)
bst = BinarySearchTree()
for value in [5, 4, 3, 2, 1]:
    bst.insert(value)
print(bst.inorder())  # Expected: [1, 2, 3, 4, 5]

print("----------------------")

# Test 6: Duplicate values should not be inserted
bst = BinarySearchTree()
for value in [8, 3, 10, 3, 8, 10]:
    bst.insert(value)
print(bst.inorder())  # Expected: [3, 8, 10]
