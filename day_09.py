#Q1:(Stack) Evaluate the postfix expression "3 4 + 2 *" in code using a stack. Print the result.

def eval_postfix(exp):
    stack=[]
    for ch in exp.split():
        if ch.isdigit():
            stack.append(int(ch))
        else:
            a=stack.pop()
            b=stack.pop()
            if ch =="+":
                stack.append(b+a)
            elif ch=="-":
                stack.append(b-a)
            elif ch=="*":
                stack.append(b*a)
            elif ch=="/":
                stack.append(b/a)
    return stack 
    
print(eval_postfix("3 4 + 2 *"))

#Q2:(Queue) Write reverse_queue(q) using a stack: dequeue everything into the stack, then enqueue it back. Test on [1, 2, 3].

def reverse_queue(q):
    stack=[]
    while len(q)!=0:
        stack.append(q.pop(0))
        
    while len(stack)!=0:
        q.append(stack.pop())
        
q=[1,2,3]
reverse_queue(q)
print(q)

#Q3:(Linked List) Write delete_first(head) returning the new head (None for an empty list). Build 1→2→3, delete the first node, print the list.

class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next
    
def delete_first(head):
    if head is None:
        return None
    else:
        if head.next==None:
            return None
        else:
            head=head.next
            return head

def print_list(head):
    current=head
    while current!=None:
        print(current.data)
        current=current.next

n1=ListNode(1)
n2=ListNode(2)
n3=ListNode(3)
n1.next=n2
n2.next=n3
head=n1
head=delete_first(head)
print_list(head)

#Q4:(Tree) Write sum_tree(root) returning the sum of all node values. Tree: root 5, left 3, right 7.

class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

def sum_tree(root):
    if root is None:
        return 0
    return root.data + sum_tree(root.left) + sum_tree(root.right)

root = TreeNode(5)
root.left = TreeNode(3)
root.right = TreeNode(7)
print(sum_tree(root))

'''
Q5:(Complexity) Time complexity of for i in range(n): j = 1; while j < n: j = j * 2, with the reason.
for i in range(n):
    j=1:
    while j<n:
        j=j*2
sol:
for i=1, j=1,2,4,8,.....,n
let inner loop iterates for  k times before terminating so 
2^k=n (for simplicity considering the equality)
log_2(2^k)=log_2(n)  [taking log_2 both side ] 
k=log_2(n)
for single value of i, outer loop works for log_2(n) times 
now i iterates for n times so the 
time complexity=O(n*log_2(n))=O(n.log(n)) [neglecting 2 as constant]
'''