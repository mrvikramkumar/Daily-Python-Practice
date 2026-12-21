#Q1:(Stack) Write peek_or_none(stack) for a list-stack: return the top, or None if empty. Test on [] and [7, 8].

def peek_or_none(stack):
    if len(stack)==0:
        return None
    else:
        return stack[-1]

print(peek_or_none([]))
print(peek_or_none([7,8]))

#Q2:(Queue) Write rotate_queue(q) that moves the front element to the rear. Start with [5, 10, 15], call it twice, print the queue.

def rotate_queue(q):
    if len(q)==1:
        return q
    else:
        front=q.pop(0)
        q.append(front)
    return q
q=[5,10,15]
print(rotate_queue(q))
print(rotate_queue(q))

#Q3:(Linked List) Write count_value(head, x) returning how many nodes hold x. List 1→2→2→3, x = 2.

class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next
    
def count_value(head,x):
    if head is None:
        return None 
    else:
        count=0
        current=head
        while current!=None:
            if current.data==x:
                count+=1
                current=current.next
            else:
                current=current.next
    return count
n1=ListNode(1)
n2=ListNode(2)
n3=ListNode(2)
n4=ListNode(3)
n1.next=n2
n2.next=n3
n3.next=n4
head=n1

print(count_value(head,2))


#Q4:(Tree) Write postorder(root) for the same tree as Day 6 Q4. Print the traversal.

class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right
    
def postorder(root):
    if root is None:
        return None
    
    postorder(root.left)
    postorder(root.right)
    print(root.data, end=" ")

root=TreeNode(2)
root.left=TreeNode(1)
root.right=TreeNode(3)
postorder(root)

'''
Q5:(Complexity) Time complexity of i = 1; while i < n: i = i * 2, with the reason.
i=1
while i<n:
    i=i*2

soln:
i=1,2,4,8,16,.........n
so let after kth term i would be greater than or equal to  n, so 
2^k<=n 
for simplification let 2^k=n
taking log_2 both side we get
log_2(2^k)=log_2(n)
k=log_2(n)
i.e after k iternations loop will be terminated so 
time complexity=O(log_2(n))=O(log(n)) as 2 is constant
'''