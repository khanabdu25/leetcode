from linked_list import LinkedList

# Test 1: Empty linked list
ll = LinkedList()
ll.rotate(2)
print(ll.display())  # Expected: []
print(ll.length())  # Expected: 0

print("----------------------")

# Test 2: Single-node list
ll = LinkedList()
ll.append(10)
ll.rotate(3)
print(ll.display())  # Expected: [10]
print(ll.length())  # Expected: 1

print("----------------------")

# Test 3: Rotate by 0
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.append(50)
ll.rotate(0)
print(ll.display())  # Expected: [10, 20, 30, 40, 50]
print(ll.length())  # Expected: 5

print("----------------------")

# Test 4: Rotate by 1
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.append(50)
ll.rotate(1)
print(ll.display())  # Expected: [50, 10, 20, 30, 40]
print(ll.length())  # Expected: 5

print("----------------------")

# Test 5: Rotate by 2
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.append(50)
ll.rotate(2)
print(ll.display())  # Expected: [40, 50, 10, 20, 30]
print(ll.length())  # Expected: 5

print("----------------------")

# Test 6: Rotate by list length
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.append(50)
ll.rotate(5)
print(ll.display())  # Expected: [10, 20, 30, 40, 50]
print(ll.length())  # Expected: 5

print("----------------------")

# Test 7: Rotate by greater than list length
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.append(50)
ll.rotate(7)
print(ll.display())  # Expected: [40, 50, 10, 20, 30]
print(ll.length())  # Expected: 5

print("----------------------")

# Test 8: Rotate by a multiple of list length
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.append(50)
ll.rotate(10)
print(ll.display())  # Expected: [10, 20, 30, 40, 50]
print(ll.length())  # Expected: 5

print("----------------------")

# Test 9: Rotate a two-node list
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.rotate(1)
print(ll.display())  # Expected: [20, 10]
print(ll.length())  # Expected: 2

print("----------------------")

# Test 10: Negative k (not required unless you choose to support it)
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.rotate(-1)
print(
    ll.display()
)  # Expected: Implementation-dependent unless negative rotations are supported
print(ll.length())  # Expected: 3
