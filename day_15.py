#Q1:(Stack) Extend infix_to_postfix to handle brackets. Test "(A+B)*C" (expected AB+C*).
def infix_to_postfix(exp):
    dic={'/':2,'*':2,'+':1,'-':1}
    output=""
    stack=[]
    for ch in exp:
        if ch.isalpha():
            output+=ch
        elif ch=='(':
            stack.append(ch)
        elif ch==')':
            while stack and stack[-1]!='(':
                output+=stack.pop()
            stack.pop()
        else:
            while stack and stack[-1]!='(' and dic[stack[-1]]>=dic[ch]:
                output+=stack.pop() 
            stack.append(ch)
    while stack:
        output+=stack.pop()
    return output

print(infix_to_postfix("(A+B)*C"))


#Q2:(Queue) Write reverse_queue_recursive(q): dequeue the front, recurse, enqueue it back. Test [1, 2, 3, 4].

def reverse_queue_recursive(q):
    if len(q)==0:
        return 
    x=q.pop(0)
    reverse_queue_recursive(q)
    q.append(x)

q=[1,2,3,4]
reverse_queue_recursive(q)
print(q)

#Q3:(Linked List) Write is_palindrome_list(head) by copying the values into a list. Test 1→2→2→1 and 1→2→3. In a comment, state the space complexity.
class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def is_palindrome_list(head):
    current=head
    lst=[]
    while current!=None:
        lst.append(current.data)
        current=current.next
    
    i=0
    j=-1
    while i < len(lst)//2:
        if lst[i]==lst[j]:
            i+=1
            j-=1
        else:
            return False
    return True

a1=ListNode(1)
a2=ListNode(2)
a3=ListNode(2)
a4=ListNode(1)
a1.next=a2
a2.next=a3
a3.next=a4
head=a1
print(is_palindrome_list(head))
b1=ListNode(1)
b2=ListNode(2)
b3=ListNode(3)
b1.next=b2
b2.next=b3
head=b1
print(is_palindrome_list(head))
# its space complexity is O(n) because the list stores all the node values

#Q4:(Tree) Write mirror(root) that swaps left and right children at every node recursively. Print the inorder traversal before and after.
class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

def mirror(root):
    if root is None:
        return 
    
    root.left,root.right=root.right,root.left
    mirror(root.left)
    mirror(root.right)

def inorder(root):
    if root is None:
        return None 
    
    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)

root=TreeNode(1)
root.left=TreeNode(2)
root.right=TreeNode(3)
root.left.left=TreeNode(4)
root.left.right=TreeNode(5)

inorder(root)
mirror(root)
print(" ")
inorder(root)

'''
Q5(Complexity) Give the time complexity with a one-line reason for each:
# (a)
for i in range(0, n, 2): 
    print(i)
=>the order is 0,2,4,6,.....n , let after k iterations its equal to greater than n 
so 2k=n [for simplifying taking equal sign ] 
so T(n)=O(n/2)=O(n) neglecting the constant 

# (b)
i = 1
while i < n: i = i * 2
=> the order is 1,2,4,8,.....n , let after k iterations its equal to greater than n 
so 2^k=n [for simplifying taking equal sign ]
log_2(2^k)=log_2(n)
=>k=log_2(n) 
so T(n)=O(log (n)) neglecting the constant 

# (c)
for i in range(n):
    for j in range(i): 
        print(j)
=>for i=0->j runs for 0 times 
for i=1-> j runs for 1 times
for i=2-> j runs for 2 times
.......... 
.........
for i=n -> j runs for n times 
so the loop runs for 0+1+2+3+4+5+.........+n=n(n+1)/2
so T(n)=O((n^2+n)/2)=O(n^2)

# (d)
def f(n):
    if n == 0: 
        return 1
    return f(n - 1) + f(n - 1)

=>for f(0): func is called 1 times
for f(1): func is called 2 times
for f(2): func is called 4 times
for f(3): func is called 8 times
::::::::
for f(n): func is called 2^n times 
so the total work =2^(n+1)-1
so T(n)=O(2^n)
'''