from binary_search_tree import BinarySearchTree

# Test 1: Empty tree is not applicable (both values are guaranteed to exist)

# Test 1: LCA is an ancestor in the left subtree
bst = BinarySearchTree()
for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    bst.insert(value)
print(bst.lowest_common_ancestor(1, 7))  # Expected: 3

print("----------------------")

# Test 2: LCA is an ancestor in the right subtree
print(bst.lowest_common_ancestor(13, 14))  # Expected: 14

print("----------------------")

# Test 3: LCA is the root
print(bst.lowest_common_ancestor(1, 14))  # Expected: 8

print("----------------------")

# Test 4: One value is the ancestor of the other
print(bst.lowest_common_ancestor(8, 7))  # Expected: 8

print("----------------------")

# Test 5: Both values are in the same smaller subtree
print(bst.lowest_common_ancestor(4, 7))  # Expected: 6

print("----------------------")

# Test 6: Same value for both inputs
print(bst.lowest_common_ancestor(6, 6))  # Expected: 6

print("----------------------")

# Test 7: LCA is the root of a right-skewed tree
bst = BinarySearchTree()
for value in [1, 2, 3, 4, 5]:
    bst.insert(value)
print(bst.lowest_common_ancestor(2, 5))  # Expected: 2

print("----------------------")

# Test 8: LCA is the root of a left-skewed tree
bst = BinarySearchTree()
for value in [5, 4, 3, 2, 1]:
    bst.insert(value)
print(bst.lowest_common_ancestor(2, 5))  # Expected: 5

print("----------------------")

# Test 9: LCA is deep in a right-skewed tree
print(bst.lowest_common_ancestor(2, 1))  # Expected: 2

print("----------------------")

# Test 10: LCA is deep in a left-skewed tree
print(bst.lowest_common_ancestor(3, 1))  # Expected: 3

# Test: One value is the ancestor of the other
bst = BinarySearchTree()
for value in [8, 5, 3]:
    bst.insert(value)

print(bst.lowest_common_ancestor(3, 5))  # Expected: 5
print(bst.lowest_common_ancestor(5, 3))  # Expected: 5
print(bst.lowest_common_ancestor(8, 3))  # Expected: 8
print(bst.lowest_common_ancestor(3, 8))  # Expected: 8
