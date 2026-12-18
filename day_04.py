#Q1:(Stack) Create a Stack class using a Python list with methods push, pop, peek and is_empty. Push 10, 20, 30. Print the result of peek(), then call pop() and print what it returns, then print peek() again.

class Stack:
    def __init__(self):
        self.stack=[]
    
    def push(self,x):
        self.stack.append(x)

    def pop(self):
        if len(self.stack)==0:
            return None
        else:
            removed=self.stack[-1]
            self.stack.pop()
            return removed

    def peek(self):
        if len(self.stack)==0:
            return None
        else:
            return self.stack[-1]

    def is_empty(self):
        if len(self.stack)==0:
            return True
        else:
            return False

s=Stack()
s.push(10)
s.push(20)
s.push(30)
print(s.peek())
print(s.pop())
print(s.peek())

#Q2:(Queue) Using a Python list, write enqueue(q, x) and dequeue(q) functions. Enqueue 1, 2, 3, then dequeue twice. Print the two dequeued values and the remaining list.

def enqueue(q,x):
    q.append(x)

def dequeue(q):
    if len(q)==0:
        return None
    else:
        removed=q[0]
        q.pop(0)
        return removed

q=[]
enqueue(q,1)
enqueue(q,2)
enqueue(q,3)
print(dequeue(q))
print(dequeue(q))
print(q)

#Q3:(Linked List) Build the list 1 → 2 → 3 using a ListNode class. Write print_list(head) that prints the values in order, and length(head) that returns the number of nodes. Print both results.

class ListNode:
    def __init__(self,data):
        self.data=data
        self.next=None

def print_list(head):
    current=head
    while current!=None:
        print(current.data , end=" ")
        current=current.next

def length(head):
    count=0
    current=head
    while current!=None:
        count+=1
        current=current.next
    return count 

n1=ListNode(1)
n2=ListNode(2)
n3=ListNode(3)
n1.next=n2
n2.next=n3
head=n1
print_list(head)
print(length(head))

#Q4:(Tree) Build a tree with root 2, left child 1 and right child 3 using a TreeNode class. Write inorder(root) and print the traversal.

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

root=TreeNode(2)
root.left=TreeNode(1)
root.right=TreeNode(3)
inorder(root)

#Q5:(Complexity) In a comment: what is the time complexity of the code below, and why?
'''
for i in range(n):
    print(i)
for j in range(n):
    print(j)

sol:
time complexity=O(n+n)=O(2n)=O(n) due to dominant property 
as two for loop was executed independently for n times 
'''