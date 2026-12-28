# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        cur1 = list1
        cur2 = list2

        if cur1 is None:
                return cur2
        if cur2 is None:
                return cur1

        if cur1.val < cur2.val:
            merged_head = cur1
            cur1 = cur1.next
        else:
            merged_head = cur2
            cur2 = cur2.next

        tail = merged_head

        while cur1 is not None and cur2 is not None:
            nextNode1 = cur1.next
            nextNode2 = cur2.next

            if cur1.val < cur2.val:
                tail.next = cur1
                cur1 = nextNode1
                tail = tail.next
            else:
                tail.next = cur2
                cur2 = nextNode2
                tail = tail.next
            
        if cur1 is not None:
            tail.next = cur1
        else:
            tail.next = cur2
            
        return merged_head


        