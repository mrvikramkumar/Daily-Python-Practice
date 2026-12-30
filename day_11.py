#Q1:(Stack) Evaluate "2 3 1 * + 9 -" in code using a stack. Print the result (expected -4).
def eval(exp):
    stack=[]
    for ch in exp.split():
        if ch.isdigit():
            stack.append(int(ch))
        else:
            a=stack.pop()
            b=stack.pop()
            if ch=="+":
                stack.append(b+a)
            elif ch=="-":
                stack.append(b-a)
            elif ch=="*":
                stack.append(b*a)
            else:
                 stack.append(b/a)
    return stack[0]
print(eval("2 3 1 * + 9 -"))

#Q2:(Queue) Use a list as a queue. Start with "1". Repeat 5 times: dequeue x, print it, enqueue x+"0" and x+"1". Expected output: 1 10 11 100 101.
q=["1"]
for i in range(5):
    x=q.pop(0)
    print(x, end=" ")
    q.append(x+"0")
    q.append(x+"1")

#Q3:(Linked List) Write delete_value(head, x) deleting the first node with value x and returning the head. Build 1→2→3→4, delete 3, then delete 1, print the list after each.
class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def delete_value(head,x):
    if head.data==x:
        head=head.next
        return head
    current=head
    while current!=None:
        if current.next is not None:
            if current.next.data==x:
                current.next=current.next.next
                return head
            else:
                current=current.next
        else:
            current=current.next
    return head

def print_list(head):
    current=head
    while current!=None:
        print(current.data, end=" ")
        current=current.next

n1=ListNode(1)                
n2=ListNode(2)
n3=ListNode(3)
n4=ListNode(4)
n1.next=n2
n2.next=n3
n3.next=n4
head=n1
head=delete_value(head,3)
print_list(head)
head=delete_value(head,5)
print_list(head)

#Q4:(Tree) Write max_value(root) using recursion. Tree: root 4, left 2, right 9 (right child has a left child 7). Print the result.
class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

def max_value(root):
    if root is None:
        return float('-inf')
    left_max=max_value(root.left)
    right_max=max_value(root.right)
    return max(root.data,left_max,right_max)

root=TreeNode(4)
root.left=TreeNode(2)
root.right=TreeNode(9)
root.right.left=TreeNode(7)
print(max_value(root))

'''Q5:(Complexity) In a comment, give the time complexity of: (a) binary search on a sorted array, (b) inserting at the head of a singly linked list, (c) accessing the i-th element of a linked list, (d) enqueue in a circular array queue.
a.binary search in sorted array : after each iteration the range reduces to half , so its like n,n/2,n/4,n/8....... so  the time complexity=O(log n)
b.inserting at the head of a singly linked list:its time complexity=O(1)
c.accessing the i-th element of the linked list=O(n) -> it is the worst case senario where the i-th element can be the last element
d.enqueue in a circular array queue=O(1) 
'''