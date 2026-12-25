class Node {
    Node prev;
    Node next;
    int val;
    
    public Node(int value) {
        val = value;
    }
}

class MyLinkedList {
    private Node head;
    private Node tail;
    private int length;
    
    public MyLinkedList() {
        head = tail = null;
        length = 0;
    }
    
    public int get(int index) {
        if (index < 0 || index >= length) return -1;
        Node curr = head;
        for (int i=0; i<index; i++) curr = curr.next;
        return curr.val;
    }
    
    public void addAtHead(int val) {
        Node n = new Node(val);
        if (length==0) {head=tail=n;}
        else {head.prev = n; n.next = head; head = n;}
        length++;
    }
    
    public void addAtTail(int val) {
        Node n = new Node(val);
        if (length==0) {head=tail=n;}
        else {tail.next = n; n.prev = tail; tail = n;}
        length++;
    }
    
    public void addAtIndex(int index, int val) {
        if (index < 0 || index > length) return;
        if (index==0) {addAtHead(val); return;}
        if (index==length) {addAtTail(val); return;}
        Node curr = head;
        for (int i=0; i< index; i++) curr = curr.next;
        Node n = new Node(val);
        n.prev = curr.prev; n.next = curr;
        curr.prev.next = n; curr.prev = n;
        length++;
    }
    
    public void deleteAtIndex(int index) {
        if (index < 0 || index >= length) return;
        Node curr = head;
        for (int i=0; i<index; i++) curr = curr.next;
        if (curr.prev == null) head = head.next; else curr.prev.next = curr.next;
        if (curr.next == null) tail = tail.prev; else curr.next.prev = curr.prev;
        length--;
    }
}

/**
 * Your MyLinkedList object will be instantiated and called as such:
 * MyLinkedList obj = new MyLinkedList();
 * int param_1 = obj.get(index);
 * obj.addAtHead(val);
 * obj.addAtTail(val);
 * obj.addAtIndex(index,val);
 * obj.deleteAtIndex(index);
 */