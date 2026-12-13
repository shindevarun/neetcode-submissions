# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Create a dummy treenode to start. Create a iterator called curr that initially points to dummy
# The key idea is you will mainly work with curr and curr.next to appropriately build the links
# So while list1 and list2 are not Null (null meaning one of them reached the end of the list),
# you will compare the val are l1 and l2. the curr.next will point to the list which has the
# smaller value and then you can move that lists pointer (list1 or list2) to that list.next
# then always move curr to curr.next
# after that while loop stops, you know one of the lists has reached the end but it is possible
# that the other lists still has elements remaining
# then what you can do is set curr.next = list2 or list2 which sets next to whichever list is
# not null. Finally dummy holds the beginning of the list so return dummy.next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        while list1 and list2:
            if list1.val < list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next

            curr = curr.next

        curr.next = list1 or list2

        return dummy.next