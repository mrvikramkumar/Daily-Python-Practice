#Q1:(Stack) Evaluate the postfix expression 5 6 2 + * 12 4 / -. Show the stack contents after each token.
'''
initially let the stack=[]
now 5 wash pushed , stack=[5] then 6 was pushed so stack=[5,6] and then 2 was pushed so stack=[5,6,2]
now the next term is operator=+ so first 2 was pop and then 6 and the result=6+2=8 is then agained pushed so stack=[5,8]
now the operator=* so again 8 then 5 was pop and result=5*8=40 was push so the stack=[40]
again the next term 12 was push so the stack=[40, 12] and then 4 so stack=[40,12,4] 
now the operator is / so the 4 and 12 was pop and the result=12/4=3 was pushe so the stack=[40,3]
at last the operator is - so the 3 and 40 was pop and the result=40-3=37 was push 
so at last the stack=[37]
'''

'''(Queue) A circular queue uses an array of size 6 (indices 0 to 5). Initially front = rear = 0 (empty).
enqueue: if (rear + 1) % 6 == front the queue is full; otherwise rear = (rear + 1) % 6, then store at arr[rear].
dequeue: if front != rear, then front = (front + 1) % 6 and return arr[front].
Starting from empty, perform 5 enqueues, then 2 dequeues, then 3 enqueues. How many of the last 3 enqueues succeed, and why? What is the maximum number of elements this queue can ever hold?

sol:
the size of array is 6 , so it can hold maximum 5 elements 
initilly front=rear=0 means the array is empty 
now the 5 enqueues performed,
so after first enqueue front=0 and rear=(0+1)%6=1 
again after second enqueue front=0 and rear=(0+2)%6=2
again after third enqueue front=0 and rear=(0+3)%6=3
after fourth enqueue front=0 and rear=(0+4)%6=4
after fifth enqueue front=0 and rear=(0+5)%6=5
here front=0 and rear=5 so front!=rear so we can perform dequeue
 after first dequeue front=(0+1)%6=1 and rear=5
after second dequeue front=(0+2)%6=2 and rear=5
so after 5 enqueue and 2 dequeue , front=2 and rear=5
again after first enqueue front=2 and rear=(5+1)%6=0 and now check (rear+1)%6=1!=front so not full
after second enqueue front=2 and rear=(0+1)%6=1  and now (rear+1)%6=2==front so the queue is full 
so the third enqueue will not succceed
'''

#Q3:(Linked List) Define a Node class and write reverse_list(head) that reverses a singly linked list and returns the new head. Build the list 1 → 2 → 3 → 4, reverse it, and print the values in order.

#sol:
class Node:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def reverse(head):
    prev=None
    current=head
    while current!=None:
        nxt=current.next
        current.next=prev
        prev=current
        current=nxt
    head=prev
    return head

values=[1,2,3,4]
head=Node(values[0])
current=head
for val in values[1:]:
    current.next=Node(val)
    current=current.next

new_head=reverse(head)
curr=new_head
while curr is not None:
    print(curr.data, end="->" if curr.next!=None else "\n")
    curr=curr.next

#Q4:(Tree) Insert the keys 15, 10, 20, 8, 12, 17, 25 into an empty BST in this order. Write the preorder and postorder traversals and the height of the tree (a single node has height 0). Then write inorder(root) in code and print the result.


'''
preorder traversal(root->left->right):15,10,8,12,20,17,25
postorder traversal(left->right->root):8,12,10,17,25,20,15
height=2
'''

class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)

def insert(root,key):
    if root is None:
        return TreeNode(key)
    if key<root.data:
        root.left=insert(root.left,key)
    else:
        root.right=insert(root.right,key)
    return root

root =None
lst=[15, 10, 20, 8, 12, 17, 25]
for x in lst:
    root=insert(root,x)
inorder(root)
print()

#Q5:(Hashing) A hash table of size 7 uses h(k) = k mod 7 with linear probing. Insert 10, 17, 24, 3, 14 in this order. Write the final table (index → key). Then find the number of probes in an unsuccessful search for key 31, counting the probe that hits the empty slot.
'''
10: 10 mod 7 = 3 (empty) -> index 3 stored .
17: 17 mod 7 = 3 (occupied) -> (3 + 1)%7 = 4 (empty) -> index 4  stored.
24: 24 mod 7 = 3 (occupied) -> 4 (occupied) -> 5 (empty) -> index 5  stored.
3: 3 mod 7 = 3 (occupied) -> 4 (occupied) -> 5 (occupied) -> 6 (empty) -> index 6 store.
14: 14 mod 7 = 0 (empty) -> index 0  store.
2. Final Hash Table
Index	Key
0   	14
1	    Empty
2	    Empty
3	    10
4	    17
5	    24
6	    3

unsuccessful search for key 31
initial hash=31%7=3
Probe 1: Index 3 -> 10 (occupied)
Probe 2: Index 4 -> 17 (occupid)
Probe 3: Index 5 -> 24 (occupied)
Probe 4: Index 6 -> 3 (occupied)
Probe 5: Index (3 + 4)%7 = 0 -> 14 (occupied)
Probe 6: Index (3 + 5)%7 = 1 -> Empty (searching stopped)

so total 6 probes
'''