from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None and list2 is None:
            return None
        if list1 is None:
            return list2
        if list2 is None:
            return list1
            
        curr_node = ListNode(0)
        mergedList = curr_node
        
        
        list1_copy = list1
        list2_copy = list2
        
        while list1_copy is not None and list2_copy is not None:
            if list1_copy.val <= list2_copy.val:
                # curr_node.next = ListNode(list1_copy.val)
                curr_node.next = list1_copy
                list1_copy = list1_copy.next
            else:
                # curr_node.next = ListNode(list2_copy.val)
                curr_node.next = list2_copy
                list2_copy = list2_copy.next
                
            curr_node = curr_node.next
                
        # copy the rest 
        if list1_copy is None and list2_copy is None:
            return mergedList.next
        
        if list1_copy is None:
            while list2_copy is not None:
                # curr_node.next = ListNode(list2_copy.val)
                curr_node.next = list2_copy
                curr_node = curr_node.next
                list2_copy = list2_copy.next
        else:
            while list1_copy is not None:
                # curr_node.next = ListNode(list1_copy.val)
                curr_node.next = list1_copy
                curr_node = curr_node.next
                list1_copy = list1_copy.next
        
        return mergedList.next