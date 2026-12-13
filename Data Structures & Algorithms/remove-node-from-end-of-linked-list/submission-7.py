# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Can solve this with 2 pointers. Create dummy node which connects to head. Set left to dummy
# and right to head. Move right by n steps. Now the seperation between left and right is n.
# This means that if you move both simultaneously, by the time right reaches null at the end of
# the list, left will reach the node prior to the one you want to delete. So that's the iteration
# condition. Now left is at the correct spot and skip the wanted node by doing left.next =
# left.next.next
# then return dummy.next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        left = dummy
        right = head

        for i in range(n):
            right = right.next

        while right:
            right = right.next
            left = left.next

        left.next = left.next.next
        return dummy.next
        