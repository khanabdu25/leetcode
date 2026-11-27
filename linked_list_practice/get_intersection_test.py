from linked_list import LinkedList
from node import Node


def get_intersection(list1, list2):
    if not list1 or not list2:
        return None

    if list1 == list2:
        return list1

    l1 = list1
    l2 = list2

    while l1 is not None:
        if l1.next is None or l2.next is None:
            return None

        if l1.next == l2.next:
            print(f"found {l1.next.value} as the intersection node")
            return l1.next

        l1 = l1.next
        l2 = l2.next


# Test 1: Both lists empty
ll1 = LinkedList()
ll2 = LinkedList()
print(get_intersection(ll1.head, ll2.head))  # Expected: None

print("----------------------")

# Test 2: First list empty
ll1 = LinkedList()
ll2 = LinkedList()
ll2.append(10)
ll2.append(20)
print(get_intersection(ll1.head, ll2.head))  # Expected: None

print("----------------------")

# Test 3: No intersection, even though values overlap
ll1 = LinkedList()
ll1.append(10)
ll1.append(20)
ll1.append(30)

ll2 = LinkedList()
ll2.append(20)
ll2.append(30)

print(get_intersection(ll1.head, ll2.head))  # Expected: None

print("----------------------")

# Test 4: Intersection at the heads (same linked list)
ll1 = LinkedList()
ll1.append(10)
ll1.append(20)
ll1.append(30)

print(get_intersection(ll1.head, ll1.head) is ll1.head)  # Expected: True

print("----------------------")

# Test 5: Intersection at the tail
ll1 = LinkedList()
ll1.append(10)
ll1.append(20)

ll2 = LinkedList()
ll2.append(30)

shared = Node(40)
shared.next = Node(50)

ll1.tail.next = shared
ll2.tail.next = shared

print(get_intersection(ll1.head, ll2.head) is shared)  # Expected: True

print("----------------------")

# Test 6: Intersection in the middle
ll1 = LinkedList()
ll1.append(10)
ll1.append(20)

ll2 = LinkedList()
ll2.append(30)
ll2.append(40)

shared = Node(50)
shared.next = Node(60)

ll1.tail.next = shared
ll2.tail.next = shared

print(get_intersection(ll1.head, ll2.head) is shared)  # Expected: True

print("----------------------")

# Test 7: One list is entirely contained in the other
ll1 = LinkedList()
ll1.append(10)
ll1.append(20)
ll1.append(30)
ll1.append(40)

ll2 = LinkedList()
ll2.head = ll1.head.next
ll2.tail = ll1.tail
ll2.len = 3

print(get_intersection(ll1.head, ll2.head) is ll2.head)  # Expected: True

print("----------------------")

# Test 8: Single-node shared intersection
shared = Node(100)

ll1 = LinkedList()
ll1.head = shared
ll1.tail = shared
ll1.len = 1

ll2 = LinkedList()
ll2.head = shared
ll2.tail = shared
ll2.len = 1

print(get_intersection(ll1.head, ll2.head) is shared)  # Expected: True
