# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        head=None
        current =None
        carry=0
        while l1 or l2 or carry:
            if l1:
                a=l1.val
            else:
                a=0
            if l2:
                b = l2.val
            else:
                b=0
            t=a+b+carry
            digit=t%10
            carry=t//10
            new_node=ListNode(digit)
            if head is None:
                head=new_node
                current=new_node
            else:
                current.next=new_node
                current=current.next
            if l1:
                l1=l1.next
            if l2:
               l2= l2.next
        return head