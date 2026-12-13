# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # listLen = 0
        # curr = head

        # while curr:
        #     listLen += 1
        #     curr = curr.next

        # if listLen == 1:
        #     return None
        # elif listLen == 2:
        #     if n == 1:
        #         head.next = None
        #         return head
        #     else:
        #         return head.next
        # curr = head
        
        # for i in range(listLen - n - 1):
        #     curr = curr.next

        # skip = curr.next
        # curr.next = skip.next

        # return head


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
        