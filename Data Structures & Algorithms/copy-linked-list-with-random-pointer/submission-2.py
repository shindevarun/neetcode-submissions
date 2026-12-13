"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""
# Idea is to first create the new node using the old node's value.
# Then map the old node to the new copy you created using a hashmap
# Then another iteration, run through all original nodes, get the copy using the hashmap,
# set the copy.next to the old node's next copy (map[curr.next]) and the copy.random to the 
# old node's next random (map[curr.random])
# the head of the copy will be stored in map[head] so return that
# only edge case is when curr.next and curr.random are null which has to be represented in map
# so initialize map as map = {None: None} to pass this edge case
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        myMap = {None: None}

        curr = head
        while curr:
            copy = Node(curr.val)
            myMap[curr] = copy

            curr = curr.next

        curr = head
        while curr:
            copy = myMap[curr]
            copy.next = myMap[curr.next]
            copy.random = myMap[curr.random]
            curr = curr.next

        return myMap[head]