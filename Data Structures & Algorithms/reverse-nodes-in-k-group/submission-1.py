# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        temp = head
        dummy = head
        

        while temp:
            kthNode = self.findKthNode(temp, k)

            if not kthNode:
                # if kth node is null, next chunk is < k elements
                if prevNode:
                    prevNode.next = temp
                break
            
            nextNode = kthNode.next
            kthNode.next = None
            self.reverse(temp)

            if temp == head:
                # this is the first group you are reversing do update dummy
                dummy = kthNode
            else:
                # not the first group you are reversing
                prevNode.next = kthNode

            prevNode = temp
            temp = nextNode

        return dummy

    def findKthNode(self, curr, k):
        start = 1

        while start < k:
            if curr.next:
                curr = curr.next
            else:
                return None
            start += 1

        return curr

    def reverse(self, curr):
        reverseCurr = curr
        prev = None

        while reverseCurr:
            reverseTemp = reverseCurr.next
            reverseCurr.next = prev
            prev = reverseCurr
            reverseCurr = reverseTemp

        return prev

