#Q1:(Stack) Write is_valid_pop_order(pushed, popped) by simulating a stack. Test [1,2,3,4,5] with [3,2,1,5,4] (expected True) and with [3,1,2,4,5] (expected False).
def is_valid_pop_order(pushed,popped):
    stack=[]
    j=0
    for ch in pushed:
        stack.append(ch)
        while stack and j<len(popped) and stack[-1]==popped[j]:
            stack.pop()
            j+=1
    return j == len(popped)

print(is_valid_pop_order([1,2,3,4,5],[3,2,1,5,4]))
print(is_valid_pop_order([1,2,3,4,5],[3,1,2,4,5]))

#Q2:(Queue) Implement a circular queue of capacity 5 that uses a size counter instead of leaving one slot empty. Enqueue 1 to 5 (all True), then enqueue 6 (False).
class CircularQueue:
    def __init__(self,capacity):
        self.capacity=capacity
        self.queue=[None]*capacity
        self.front=0
        self.rear=-1
        self.size=0

    def enqueue(self,x):
        if self.size==self.capacity:
            return False
        self.rear=(self.rear + 1)%self.capacity
        self.queue[self.rear]=x
        self.size+=1
        return True
    
cq=CircularQueue(5)
print(cq.enqueue(1))    
print(cq.enqueue(2))
print(cq.enqueue(3))
print(cq.enqueue(4))
print(cq.enqueue(5))
print(cq.enqueue(6))

#Q3:(Linked List) Write merge_sorted(l1, l2) for two sorted linked lists. Merge 1→3→5 and 2→4, print the result.
class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def merge_sorted(l1,l2):
    dummy=ListNode(0)
    tail=dummy
    while l1 and l2:
        if l1.data<=l2.data:
            tail.next=l1
            l1=l1.next
        else:
            tail.next=l2
            l2= l2.next
        tail=tail.next
    tail.next=l1 if l1 else l2
    head=dummy.next
    return head

def print_list(head):
    current=head
    while current!=None:
        print(current.data, end=" ")
        current=current.next

a1=ListNode(1)
a2=ListNode(3)
a3=ListNode(5)
a1.next=a2
a2.next=a3
l1=a1
b1=ListNode(2)
b2=ListNode(4)
b1.next=b2
l2=b1
head=merge_sorted(l1,l2)
print_list(head)

#Q4:(Tree) Write is_bst(root) by collecting the inorder values into a list and checking that it is strictly increasing. Test on a valid BST, and on a tree with root 5 and left child 6.
class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

def inorder(root,result):
    if root is None: 
        return 
    inorder(root.left,result)
    result.append(root.data)
    inorder(root.right, result)

def is_bst(root):
    values=[]
    inorder(root,values)
    i=1
    while i<len(values):
        if values[i]<=values[i-1]:
            return False
        i+=1
    return True

root1=TreeNode(4)
root1.left=TreeNode(2)
root1.left.left=TreeNode(1)
root1.right=TreeNode(6)
print(is_bst(root1))

root2=TreeNode(5)
root2.left=TreeNode(6)
print(is_bst(root2))

'''
Q5:(Complexity) In a comment, for an array (list) and a singly linked list with only a head pointer, give the time complexity of: insert at the head, access the i-th element, search in an unsorted collection, delete the last element.

a. insert at the head: in case of array T(n)=O(n) as you have to shift all the other element to make empty position at index0 and for linked list  T(n)=O(1) because you are inserting at the head
b. access the i-th element: in array it is T(n)=O(1) as you can search with arr[i] but in linked list taking the scenario of worst case the T(n)=O(n) as the i-th element can at the last 
c. search in an unsorted collection: in both the case the T(n)=O(n) because u really don't know where it is , it can at the last position
d. delete the last element: in array the T(n)=O(1) as you can pop out the last elmenent but in linked list , the T(n)=O(n) as you have to traverse till the last
'''