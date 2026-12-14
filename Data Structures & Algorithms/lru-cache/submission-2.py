# Essentially a massive design problem. The main idea here is we need some way to keep track
# of the order in which values are accessed.
# We can do this using a custom doubly linked list and lookup table (hashmap).
# The hashmap will have the key as the actual key given during the put operation while the value
# will be a reference to the actual node in the linked list.
# Each node will have 4 properties. A next pointer, a prev pointer, a val, and a key property
# that will point back to the reference in the lookup table so we can in O(1) access it (mainly)
# to delete the key when we overflow capacity
# The we can create a fake_head and fake_tail that will act as dummy nodes that sit on either 
# side of the actual linked list of interest. This makes things super easy when modifieng the
# first and last actual nodes of the LL
# the order of the LL will actuall determine the most to least recently used nodes.

# So then whenever we add a node, we first check if it exists in the lookup. If it does, we can
# update the node's value. And then we need to move the node to the front of the list.
# Refer to the actual implementation on how to move the node to the fron correctly with all the
# pointer stuff. Really isn't too bad actually, just need to always have a clear mental image.
# If node doesn't exist in the list, we create a new node. We can add it to lookup with key
# being the give key and value being a reference to the node we just created. Then we push this
# node into the beginning of the linked list. Now since we created a new node and put it into the 
# ll, there is a chance we exeeded capacity in this operation. So check if len(lookup) > capacity
# and if so, we need to remove the last node in the linked list (the LRU node) but updating
# pointers and then remove the associated key from the lookup
# That's the put. For get, pretty simple as well. If key is in lookup, return associated value.
# And then remember to move the node to the front of the list to make the the MRU.
# If key not in lookup, return -1

# That's the whole solution. Creating the doubly linked list class and understanding the design
# and pointer intricacies / edge cases is the trickyness for this problem

# we create this Node class
class Node:
    def __init__(self, val=-1, nextt=None, prev=None, key=-1):
        self.val = val
        self.next = nextt
        self.prev = prev
        self.key = key


class LRUCache:
    def __init__(self, capacity: int):
        self.fake_head = Node()
        self.fake_tail = Node()
        self.fake_head.next = self.fake_tail
        self.fake_tail.prev = self.fake_head

        self.lookup = {}
        self.capacity = capacity


    def get(self, key: int) -> int:
        # if key is in the map, return val and move node to front of ll
        if key in self.lookup:
            currNode = self.lookup[key]
            
            # only move to front if node is not already at front
            if self.fake_head.next is not currNode:
                # evict node from current position
                left = currNode.prev
                right = currNode.next
                left.next = right
                right.prev = left

                # place node in front of list
                old_front = self.fake_head.next
                temp = old_front
                self.fake_head.next = currNode
                currNode.next = temp
                temp.prev = currNode
                currNode.preb = self.fake_head

            return currNode.val
        else:
            return -1


    def put(self, key: int, value: int) -> None:
        if key not in self.lookup:
            # if key isn't in map, create a new node and put it to the front of the list
            newNode = Node(val = value, key = key)
            self.lookup[key] = newNode

            # insert newNode in front of ll
            old_front = self.fake_head.next
            temp = old_front
            self.fake_head.next = newNode
            newNode.next = temp
            temp.prev = newNode
            newNode.prev = self.fake_head

            # if this operation puts us past capacity, evict last node
            if len(self.lookup) == self.capacity + 1:
                last = self.fake_tail.prev
                last.prev.next = self.fake_tail
                self.fake_tail.prev = last.prev

                del self.lookup[last.key]
        else:
            # key is already in the map so upate it and move to front
            currNode = self.lookup[key]
            currNode.val = value

            # if currNode is not already first we do this or else possible edge cases
            if self.fake_head.next is not currNode:
                # first get the left and right nodes of where the currNode was in the ll
                # and remove the node by adjusting left node and right nodes' pointers
                left = currNode.prev
                right = currNode.next
                left.next = right
                right.prev = left

                # insert currNode into the front of the list
                old_front = self.fake_head.next
                temp = old_front
                self.fake_head.next = currNode
                currNode.next = temp
                temp.prev = currNode
                currNode.prev = self.fake_head


        
