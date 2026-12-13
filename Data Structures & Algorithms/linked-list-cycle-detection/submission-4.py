# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Slow and fast pointer technique. Slow pointer moves only 1 node forward in time while fast
# moves 2. If fast ever meets slow, cycle exists
# Initialize both to head and loop runs while fast and fast.next exist
# first always move both pointer inside loop. Then if they are equal, return True
# after loop ends, fast has reached the end of list so if list has end, no cycle exists
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False


        