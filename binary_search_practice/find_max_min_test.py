from binary_search_tree import BinarySearchTree

# Test 1: Empty tree
bst = BinarySearchTree()
print(bst.find_min())  # Expected: None
print(bst.find_max())  # Expected: None

print("----------------------")

# Test 2: Single-node tree
bst = BinarySearchTree()
bst.insert(8)
print(bst.find_min())  # Expected: 8
print(bst.find_max())  # Expected: 8

print("----------------------")

# Test 3: Original example
bst = BinarySearchTree()
for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    bst.insert(value)
print(bst.find_min())  # Expected: 1
print(bst.find_max())  # Expected: 14

print("----------------------")

# Test 4: Right-skewed tree
bst = BinarySearchTree()
for value in [1, 2, 3, 4, 5]:
    bst.insert(value)
print(bst.find_min())  # Expected: 1
print(bst.find_max())  # Expected: 5

print("----------------------")

# Test 5: Left-skewed tree
bst = BinarySearchTree()
for value in [5, 4, 3, 2, 1]:
    bst.insert(value)
print(bst.find_min())  # Expected: 1
print(bst.find_max())  # Expected: 5

print("----------------------")

# Test 6: Negative and positive values
bst = BinarySearchTree()
for value in [0, -10, 10, -20, 5, 20]:
    bst.insert(value)
print(bst.find_min())  # Expected: -20
print(bst.find_max())  # Expected: 20

print("----------------------")

# Test 7: Two-node tree
bst = BinarySearchTree()
bst.insert(10)
bst.insert(5)
print(bst.find_min())  # Expected: 5
print(bst.find_max())  # Expected: 10

print("----------------------")

# Test 8: Two-node tree, opposite insertion order
bst = BinarySearchTree()
bst.insert(5)
bst.insert(10)
print(bst.find_min())  # Expected: 5
print(bst.find_max())  # Expected: 10

print("----------------------")

# Test 9: Duplicate insertions
bst = BinarySearchTree()
for value in [8, 3, 10, 3, 8, 10]:
    bst.insert(value)
print(bst.find_min())  # Expected: 3
print(bst.find_max())  # Expected: 10

print("----------------------")

# Test 10: Larger tree
bst = BinarySearchTree()
for value in [50, 25, 75, 10, 40, 60, 90, 5, 15, 80, 100]:
    bst.insert(value)
print(bst.find_min())  # Expected: 5
print(bst.find_max())  # Expected: 100
