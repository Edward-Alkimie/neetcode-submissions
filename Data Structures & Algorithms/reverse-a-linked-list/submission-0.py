# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new_head = None 
        curr_node = head

        while curr_node:
            new_head = ListNode(curr_node.val, new_head)
            curr_node = curr_node.next 

        return new_head
        