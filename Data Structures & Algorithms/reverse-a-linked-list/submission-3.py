# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Initialize curr to head and prev to null
# Iterate while curr is not None
# algorithm is first set temp to curr.next, then move curr.next to point to prev, then move prev to curr
# then move curr to temp
# at the end prev will be pointing to the end (new beginning) of l.l. so return prev
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return prev