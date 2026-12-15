# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head


        curr = dummy
        prev = None
        for i in range(left):
            prev = curr
            curr = curr.next


        prevGroup = prev


        nextnode = None
        prev = None
        for i in range(right-left+1):
            nextnode = curr.next
            curr.next = prev
            prev = curr
            curr = nextnode

        # curr has 4
        prevGroup.next.next = curr
        prevGroup.next = prev

        
        return dummy.next
        