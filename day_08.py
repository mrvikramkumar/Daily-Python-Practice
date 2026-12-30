#Q1:(Stack) Convert a decimal number to binary using a stack (push remainders, then pop). Print the result for 10 (expected 1010).

def push(stack,x):
    stack.append(x)

def pop(stack):
    return stack.pop()

def to_binary(n):
    stack=[]
    i=n
    while i>0:
        push(stack,i%2)
        i=i//2
    result=""
    while len(stack)!=0:
        result+=str(pop(stack))
    return result
print(to_binary(10))

#Q2:(Queue) Write a Queue class with enqueue, dequeue, size, is_empty. Enqueue 1, 2, 3, dequeue once, then print size() and is_empty().

class Queue:
    def __init__(self):
        self.queue=[]

    def enqueue(self,x):
        self.queue.append(x)
    
    def dequeue(self):
        if not self.queue:
            return None
        else:
            return self.queue.pop(0)

    def size(self):
        return len(self.queue)
    
    def is_empty(self):
        if len(self.queue)==0:
            return True
        else:
            return False

q=Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.dequeue()
print(q.size())
print(q.is_empty())

#Q3:(Linked List) Write insert_at_start(head, value) returning the new head. Build 2→3, insert 1, print the list.

class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def insert_at_start(head,value):
    new_node=ListNode(value)
    new_node.next=head
    head=new_node
    return head

def print_node(head):
    current=head
    while current!=None:
        print(current.data)
        current=current.next
    
n1=ListNode(2)
n2=ListNode(3)
n1.next=n2
head=n1
head=insert_at_start(head,1)
print_node(head)

#Q4:(Tree) Write leaf_count(root). Tree: root 4, left 2 (children 1 and 3), right 6. Print the result.

class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right
    
def leaf_count(root):
    if root is None:
        return 0
    
    if root.left is None and root.right is None:
        return 1
    
    return leaf_count(root.left) + leaf_count(root.right)

root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(6)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
print(leaf_count(root))   

'''
(Complexity) For for i in range(n): for j in range(i): print(i, j), write the exact number of prints in terms of n and the Big-O.
for i in range(n):
    for j in range(i):
        print(i,j)

soln:
total work(w)=1+2+3+4+5+......+n=n(n+1)/2=(n^2+n)/2
time complexity=O((n^2-n)/2)=O(n^2) removing 2 and n due to dominant property
'''