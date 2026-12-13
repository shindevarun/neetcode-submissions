# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# just trivial solution
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        def ll_to_string(l):
            s = ""
            while l:
                s += str(l.val)
                l = l.next

            return s

        
        n1 = int(ll_to_string(l1)[::-1])
        n2 = int(ll_to_string(l2)[::-1])
        sum = n1 + n2

        s = str(sum)[::-1]

        dummy = ListNode()
        curr = dummy
        for i in range(len(s)):
            new = ListNode(int(s[i]))
            curr.next = new
            curr = new

        return dummy.next

        print(n1, n2)