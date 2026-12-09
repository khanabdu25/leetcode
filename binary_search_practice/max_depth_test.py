from binary_search_tree import BinarySearchTree

# Test 1: Empty tree
bst = BinarySearchTree()
print(bst.max_depth())  # Expected: 0

print("----------------------")

# Test 2: Single-node tree
bst = BinarySearchTree()
bst.insert(8)
print(bst.max_depth())  # Expected: 1

print("----------------------")

# Test 3: Original example
bst = BinarySearchTree()
for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    bst.insert(value)
print(bst.max_depth())  # Expected: 4

print("----------------------")

# Test 4: Right-skewed tree
bst = BinarySearchTree()
for value in [1, 2, 3, 4, 5]:
    bst.insert(value)
print(bst.max_depth())  # Expected: 5

print("----------------------")

# Test 5: Left-skewed tree
bst = BinarySearchTree()
for value in [5, 4, 3, 2, 1]:
    bst.insert(value)
print(bst.max_depth())  # Expected: 5

print("----------------------")

# Test 6: Balanced tree
bst = BinarySearchTree()
for value in [8, 4, 12, 2, 6, 10, 14]:
    bst.insert(value)
print(bst.max_depth())  # Expected: 3
