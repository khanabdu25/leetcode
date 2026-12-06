from binary_search_tree import BinarySearchTree

# Test 1: Empty tree
bst = BinarySearchTree()
print(bst.preorder())  # Expected: []
print(bst.postorder())  # Expected: []

print("----------------------")

# Test 2: Single-node tree
bst = BinarySearchTree()
bst.insert(8)
print(bst.preorder())  # Expected: [8]
print(bst.postorder())  # Expected: [8]

print("----------------------")

# Test 3: Original example
bst = BinarySearchTree()
for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    bst.insert(value)

print(bst.preorder())  # Expected: [8, 3, 1, 6, 4, 7, 10, 14, 13]
print(bst.postorder())  # Expected: [1, 4, 7, 6, 3, 13, 14, 10, 8]

print("----------------------")

# Test 4: Right-skewed tree
bst = BinarySearchTree()
for value in [1, 2, 3, 4, 5]:
    bst.insert(value)

print(bst.preorder())  # Expected: [1, 2, 3, 4, 5]
print(bst.postorder())  # Expected: [5, 4, 3, 2, 1]

print("----------------------")

# Test 5: Left-skewed tree
bst = BinarySearchTree()
for value in [5, 4, 3, 2, 1]:
    bst.insert(value)

print(bst.preorder())  # Expected: [5, 4, 3, 2, 1]
print(bst.postorder())  # Expected: [1, 2, 3, 4, 5]
