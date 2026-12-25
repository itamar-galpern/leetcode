/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode reverseBetween(ListNode head, int left, int right) {
        if (left == right) return head;

        ListNode dummy = new ListNode(0, head);
        ListNode tail = dummy; 
        int limit = right-left+1;

        for (int i=0; i < limit; i++) tail = tail.next;
        
        ListNode beforeLeft = dummy;
        for (int i=0; i<left-1; i++) {
            tail = tail.next; beforeLeft = beforeLeft.next;
        }

        ListNode curr = beforeLeft.next;
        tail = tail.next;

        ListNode prev = null;
        ListNode tempHead = curr;
        while (curr != tail) {
            ListNode temp = curr.next;
            curr.next = prev;
            prev = curr; curr = temp;
        }
        tempHead.next = tail; beforeLeft.next = prev;

        return dummy.next;

    }
}