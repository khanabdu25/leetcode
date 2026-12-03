from binary_search_tree import BinarySearchTree

bst = BinarySearchTree()

print(bst.search(8))

bst.insert(8)
bst.insert(3)
bst.insert(10)
bst.insert(1)
bst.insert(6)
bst.insert(14)
bst.insert(4)
bst.insert(7)
bst.insert(13)

print(bst.search(8))
print(bst.search(100))
