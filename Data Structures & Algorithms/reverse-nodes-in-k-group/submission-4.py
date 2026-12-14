# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Simple problem to understand but just tricky to implement with so much nitty gritty pointer stuff
# Main idea: set temp to head and dummy to head. Will not use head anymore. Just dummy for sake of consistency
# Temp will dictate the start of every group essentially.
# The first we will find the kth node in the ll from temp. We create helper function for this. If the group < k
# elements, return None. 
# Assuming kthNode is not None, what we will do is first hold kthNode.next inside a new pointer called nextNode
# The set kthNode.next to None. So we have partitioned overall ll into 2, which will be helpful in reversing only 
# a segment.
# Then we can call another helper function, reverse, on temp. So this will reverse the ll from temp to the kth node.
# so w/ k=2, if we had [1, 2, 3, 4, 5], we now will have [2, 1], [3, 4, 5]. temp still points to 1. dummy still points
# to 1. kth node still points to 2. Just the links between these nodes has changed. So what we will do is first check
# if this is the first group we are reversing. which means if temp == head/dummy. If so, we can set dummy to kthNode.
# if not, we can set prevNode (which is initially None and holds the last node of the previous group)'s next pointer
# to the kthNode. 
# Finally after all this is done, we can set prevNode to temp and temp to nextNode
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
                break # done with ll bc we found a group < k
            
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

