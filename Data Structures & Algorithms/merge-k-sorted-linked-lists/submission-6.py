# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Essentially MergeSort
# you will want to essentially take every 2 adjacent lists in lists and run
# merge2lists on it. then add the merged into mergedLists. after each run
# mergedLists will contain fewer and fewer merged lists. set lists = mergedLists
# after every iteration
# then at the end when only single list remains, return that
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None

        while len(lists) > 1:
            mergedList = []

            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i+1] if (i+1) < len(lists) else None # account for odd length

                mergedList.append(self.mergeTwoLists(l1, l2))

            lists = mergedList

        return lists[0]

    def mergeTwoLists(self, l1, l2):
        dummy = ListNode()
        curr = dummy

        while l1 and l2:
            if l1.val < l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next

            curr = curr.next

        if l1:
            curr.next = l1
        if l2:
            curr.next = l2

        return dummy.next
                

