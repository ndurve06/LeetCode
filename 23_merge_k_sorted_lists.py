#Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def merge(self, ll1, ll2):
        dummy = ListNode(0)
        current = dummy
        n1 = ll1
        n2 = ll2

        while n1 is not None and n2 is not None:
            if n1.val > n2.val:
                current.next = n2
                n2 = n2.next
            else:
                current.next = n1
                n1 = n1.next
            current = current.next
        
        while n1 is not None:
            current.next = n1
            n1 = n1.next
            current = current.next

        while n2 is not None:
            current.next = n2
            n2 = n2.next
            current = current.next

        return dummy.next

    def mergeKLists(self, lists):
        if len(lists) == 0:
            return None

        output = lists[0]

        for i in range(1, len(lists)):
            output = self.merge(output, lists[i])

        return output

#runtime: 1454ms, beats 7.21%
#memory: 22.57MB, beats 93.80%