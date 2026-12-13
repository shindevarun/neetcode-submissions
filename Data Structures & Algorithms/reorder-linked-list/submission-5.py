# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Essentially break problem into 3 parts
# Part 1, find length of list then find the modpoint of list
# Part 2, Reverse everything from midpoint onwards and treat that as list2
# remove connection between midpoint - 1 and midpoint nodes to seperate both lists
# Part 3, Interweave both lists one at a time
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        curr = head
        listLen = 0
        
        # get list len
        while curr:
            listLen += 1
            curr = curr.next

        # if listLen == 1, we don't need to change anything
        if listLen == 1:
            return

        # move move a new pointer head2 to the midpoint of the list
        midpoint = listLen // 2
        
        curr = head
        for i in range(midpoint):
            curr = curr.next

        dummy = ListNode()
        head2 = dummy
        head2.next = curr
        head2 = curr

        # reverse the head2 ll
        prev = None
        while head2:
            temp = head2.next
            head2.next = prev
            prev = head2
            head2 = temp

        # we need to remove the link between the modpoint-1 and midpoint nodes to seperate lists
        curr = head
        for i in range(midpoint-1):
            curr = curr.next

        curr.next = None

        # iteratively weave the lists
        l1, l2 = head, prev
        flag = True
        while l1 and l2:
            if flag:
                temp = l1.next
                l1.next = l2
                l1 = temp
            else:
                temp = l2.next
                l2.next = l1
                l2 = temp
            
            flag = not flag

        
                
        