#Q1;(Stack) Use a plain list as a stack. Push 5, 10, 15, then pop twice. Print the list after each pop.

stack=[]
stack.append(5)
stack.append(10)
stack.append(15)
stack.pop()
print(stack)
stack.pop()
print(stack)

#Q2:(Queue) Use a list as a queue. Enqueue 3, 6, 9, 12, then dequeue once. Print the front element (without removing it) and the size.

q=[]
q.append(3)
q.append(6)
q.append(9)
q.append(12)
q.pop(0)
print(q[0])
print(len(q))

#Q3:(Linked List) Write search(head, key) returning True/False. Build 1→2→3 and search for 2 and 5.

class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def search(head,key):
    if head is None:
        return False
    current=head
    while current!=None:
        if current.data==key:
            return True
        else:
            current=current.next
    else:
        return False

q1=ListNode(1)
q2=ListNode(2)
q3=ListNode(3)
q1.next=q2
q2.next=q3
head=q1
print(search(head,2))
print(search(head,5))

#Q4:(Tree) Write preorder(root). Tree: root 2, left 1, right 3. Print the traversal.

class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

def preorder(root):
    if root is None:
        return None
    print(root.data, end=" ")
    preorder(root.left)
    preorder(root.right)

root=TreeNode(2)
root.left=TreeNode(1)
root.right=TreeNode(3)
preorder(root)

'''Q5:(Complexity) Time complexity of for i in range(n): for j in range(5): print(i, j), with the reason.
for i in range(n):
    for j in range(5):
        print(i,j)

sol:for each value of i , j prints for 5 times and i itself runs for n times
so time complexity=O(n*5)=O(5n)=O(n) due to the dominant property
'''