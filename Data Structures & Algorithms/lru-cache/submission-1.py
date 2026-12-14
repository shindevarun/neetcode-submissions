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
                left = currNode.prev
                right = currNode.next
                left.next = right
                right.prev = left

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


        
