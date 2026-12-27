#Q1:(Stack) Write infix_to_postfix(expr) for single-letter operands and + - * / (no brackets). Test "A+B*C" (expected ABC*+) and "A*B+C" (expected AB*C+). Hint: pop the stack while its top has precedence greater than or equal to the incoming operator.

def infix_to_postfix(exp):
    dic={'*':2, '/':2, '+':1, '-':1}
    output=""
    stack=[]
    for ch in exp:
        if ch.isalpha():
            output+=ch
        else:
            while stack and  dic[stack[-1]]>=dic[ch]:
                output+=stack.pop()
            stack.append(ch)
    while stack:
      output+=stack.pop()
    return output

print(infix_to_postfix("A+B*C"))
print(infix_to_postfix("A*B+C"))

'''
Q2:(Queue) A circular array queue has size 5 with front = 3 and rear = 1, using the one-empty-slot rule. On paper, how many elements are in the queue? Then verify with the formula (rear - front + n) % n in code.

n=5
front=3
rear=1
elements present on index 4, index 0 , index 1
so number of elements is 3
count=(rear-front+n)%n
print(count) # expected 3
'''

#Q3:(Linked List) Write remove_duplicates_sorted(head). Build 1→1→2→3→3, print the list after.
class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def remove_duplicates_sorted(head):
    current=head
    while  current is not None and current.next is not None:
        while current.next is not None and current.data==current.next.data:
            current.next=current.next.next
        current=current.next
    return head 

def print_list(head):
    current=head
    while current!=None:
        print(current.data, end=" ")
        current=current.next
    
n1=ListNode(1)
n2=ListNode(1)
n3=ListNode(2)
n4=ListNode(3)
n5=ListNode(3)
n1.next=n2
n2.next=n3
n3.next=n4
n4.next=n5
head=n1
head=remove_duplicates_sorted(head)
print_list(head)

#Q4:(Tree) Write level_order(root) using a queue (list). Tree: root 1, left 2 (children 4, 5), right 3. Expected output: 1 2 3 4 5.
class TreeNode:
    def __init__(self,data,left=None, right=None):
        self.data=data
        self.left=left
        self.right=right

def level_order(root):
    if root is None:
        return
    queue=[root]
    while queue:
        node=queue.pop(0)
        print(node.data, end=' ')
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

root=TreeNode(1) 
root.left=TreeNode(2) 
root.left.left=TreeNode(4) 
root.left.right=TreeNode(5) 
root.right=TreeNode(3)
level_order(root)

'''
Q5:(Complexity) Solve with a recursion tree: (a) T(n) = T(n-1) + 1, (b) T(n) = T(n/2) + 1. State the Big-O of each with the reason.
a. T(n)=T(n-1)+1
this time the work will be done for n times i.e, T(n),T(n-1),T(n-2),T(n-3)...........T(1) tak run karega
so the time complexity=O(n)
b.T(n)=T(n/2)+1
sol:the function will work for (log n) times because T(n), T(n/2), T(n/4).....T(1)
so the time complexity=O(log n)
'''