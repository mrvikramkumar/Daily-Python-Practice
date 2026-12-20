#Q1:(Stack) Write reverse_string(s) using a stack (a Python list with only append and pop): push every character, then pop them all to build the reversed string. Print the result for "GATE".

def reverse_string(s):
    stack=[]
    for ch in s:
        stack.append(ch)

    result=""
    while stack!=[]:
        removed=stack[-1]
        stack.pop()
        result+=removed
    return result

print(reverse_string("GATE"))

#Q2:(Queue) Using a Python list as a queue, do these operations in order: enqueue 4, enqueue 8, dequeue, enqueue 6, dequeue, enqueue 9. Print the dequeued values in order and the final queue.
q=[]
q.append(4)
q.append(8)
print(q.pop(0))
q.append(6)
print(q.pop(0))
q.append(9)
print(q)

#Q3:(Linked List) Write insert_at_end(head, value) that adds a new node at the end of a non-empty list and returns head. Build 1 → 2, insert 3, then print the list with print_list(head).

class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next
    
def insert_at_end(head,value):
    new_node=ListNode(value)
    current=head
    while current.next!=None:
        current=current.next
    current.next=new_node
    return head

def print_list(head):
    current=head
    while current!=None:
        print(current.data , end=" ")
        current=current.next

q1=ListNode(1)
q2=ListNode(2)
q1.next=q2
head=q1
head=insert_at_end(head,3)
print_list(head)

#Q4:(Tree) Using the tree from Day 4 (root 2, left 1, right 3), write a recursive count_nodes(root) that returns the number of nodes. Print the result.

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

def count_nodes(root):
    if root is None:
        return 0
    left_count=count_nodes(root.left)
    right_count=count_nodes(root.right)
    return 1 + left_count + right_count

root=TreeNode(2)
root.left=TreeNode(1)
root.right=TreeNode(3)
inorder(root)
print(count_nodes(root))
'''Q5:(Complexity) In a comment: what is the time complexity of the code below, and why? Also write one line on how this differs from Day 4 Q5.
for i in range(n):
    for j in range(n):
        print(i, j)

soln:
for each i, j runs for n times and i itself run for n times 
so the time complexity=O(n*n)=O(n^2)
in day 4 both the loops are run for n times so the complexity is O(n+n)=O(n)
but here j run for n times for each value of i whereas i itself run for n times

'''