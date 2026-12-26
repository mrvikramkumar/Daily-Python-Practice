#Q1:(Stack) Build a stack with capacity 4. push prints "Overflow" when full, pop prints "Underflow" when empty. Push 1 to 5, then pop 5 times.
class StackNode:
    def __init__(self,capacity):
        self.stack=[]
        self.capacity=capacity

    def push(self,x):
        if len(self.stack)>=self.capacity:
            print("Overflow")
            return 
        self.stack.append(x)
    
    def pop(self):
        if len(self.stack)==0:
            print("Underflow")
            return 
        return self.stack.pop()

s=StackNode(4)
s.push(1)
s.push(2)
s.push(3)
s.push(4)
s.push(5)
print(s.pop())
print(s.pop())
print(s.pop())
print(s.pop())
print(s.pop())

#Q2:(Queue) Implement a queue using two stacks (lists using only append and pop). Enqueue 1, 2, 3, then dequeue twice and print both values

inn=[]
out=[]
inn.append(1)
inn.append(2)
inn.append(3)
while inn:
    out.append(inn.pop())
print(out.pop())    

print(out.pop())  

#Q3:(Linked List) Write has_cycle(head) using slow and fast pointers. Test on 1→2→3→4 (no cycle), then link 4 back to 2 and test again.
class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def has_cycle(head):
    slow=head
    fast=head
    while fast is not None and fast.next is not None:
        slow=slow.next
        fast=fast.next.next 
        if fast==slow:
            return True
    return False

n1=ListNode(1)                
n2=ListNode(2)
n3=ListNode(3)
n4=ListNode(4)
n1.next=n2
n2.next=n3
n3.next=n4
n4.next=n2
head=n1
print(has_cycle(head))

#Q4:(Tree) Insert 8, 3, 10, 1, 6 into a BST. Write find_min(root) and print the result.
class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right
    
def find_min(root):
    if root is None:
        return None
    current=root
    while current.left is not None:
        current=current.left
    return current.data

root=TreeNode(8)
root.left=TreeNode(3)
root.right=TreeNode(10)
root.left.left=TreeNode(1)
root.left.right=TreeNode(6)
print(find_min(root))

'''
Q5:(Complexity) Time complexity of i = 1; while i * i <= n: i += 1, with the reason.
i=1
while i*i<=n:
    i+=1

sol:
let after k iterations , i=k , so k^2>n=>k>rt(n)
so time complexity=O(rt(n))
'''