#Q1:(Stack) On paper in a comment: start with an empty stack and do push 1, push 2, pop, push 3, push 4, pop, pop, push 5. Write the stack after each step. Then verify with code.

def push(stack,x):
    stack.append(x)
    return stack

def pop(stack):
    stack.pop()
    return stack

stack=[]
push(stack,1)
push(stack,2)
pop(stack)
push(stack,3)
push(stack,4)
pop(stack)
pop(stack)
push(stack,5)
print(stack)

'''Dry Run:
stack=[]
push(stack,1)  ->stack=[1]
push(stack,2)  ->stack=[1,2]
pop(stack)     ->stack=[1]  
push(stack,3)  ->stack=[1,3]
push(stack,4)  ->stack=[1,3,4]
pop(stack)     ->stack=[1,3]
pop(stack)     ->stack=[1]
push(stack,5)  ->stack=[1,5]
'''

#Q2:(Queue) Write merge_queues(q1, q2) returning a new queue with all of q1 followed by all of q2, without changing q1 or q2.

def merge_queues(q1,q2):
    q=[]
    
    for x in q1:
        q.append(x)
    
    for y in q2:
        q.append(y)

    return q

q1=[1,2,3]
q2=[4,5,6]
print(merge_queues(q1,q2))

#Q3:(Linked List) Write get_nth(head, n) (0-indexed) returning the value or None if out of range. List 10→20→30, test n = 1 and n = 5.

class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def get_nth(head,n): 
    current=head
    count=0
    while current!=None:
        if count==n:
            return current.data
        else:
            count+=1
            current=current.next
    return None

n1=ListNode(10)
n2=ListNode(20)
n3=ListNode(30)
n1.next=n2
n2.next=n3
head=n1
print(get_nth(head,1))
print(get_nth(head,5))

#Q4:(Tree) Insert 5, 3, 8 into a BST using your insert. Print the inorder traversal, then print search(root, 8) and search(root, 4).
class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

def insert(root,x):
    if root is None:
        root=TreeNode(x)
        return root
    if x<root.data:
        root.left=insert(root.left,x)
        return root
    elif x>=root.data:
        root.right=insert(root.right,x)
        return root

def search(root,target):
    if root is None:
        return False
    if target==root.data:
        return True
    elif target<root.data:
        return search(root.left,target)
    elif target>=root.data:
        return search(root.right,target)

def inorder(root):
    if root is None:
        return None
    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)

root = None
for x in [5, 3, 8]:
    root = insert(root, x)
inorder(root)
print()
print(search(root, 8))
print(search(root, 4))

'''
Q5:(Complexity) For def f(n): if n <= 0: return; print(n); f(n - 1), state the time and the space complexity, with reasons.
def f(n):
    if n<=0:
        return 
    print(n)
    f(n-1)

sol:f(n) call  print n then f(n-1) called that print (n-1)  
similarly then  (n-2) then (n-3) will be printed till 0 
so the function was called for (n+1) times 
so time complexity=O(n+1)=O(n) neglecting the constant term
space complexity=O(n) as the recursion call stack depth is n 
'''
