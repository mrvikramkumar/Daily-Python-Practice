#Q1:(Stack) Write is_balanced(expr) using a stack (a Python list used only with append and pop) that checks whether the brackets (), [], {} in a string are balanced. Test on "{[()]}", "{[(])}", "((" and ")(". Print all four results.

def is_balanced(exp):
    dic={')':'(', ']':'[', '}':'{'}
    stack=[]
    for ch in exp:
        if ch in "({[":
            stack.append(ch)
        elif ch in ")}]":
            if len(stack)==0:
                return False
            else:
                if stack.pop()!=dic[ch]:
                    return False
    return len(stack)==0

print(is_balanced("{[()]}"))
print(is_balanced("{[(])}"))
print(is_balanced("(("))
print(is_balanced(")("))

#Q2:(Queue) Implement a circular queue class with capacity 5 (one slot kept empty, same rules as Day 2 Q2), with enqueue, dequeue, is_full and is_empty. Do: enqueue 10, 20, 30, 40; dequeue twice; enqueue 50, 60, 70. Print the result of each operation (a failed enqueue should print False) and the final contents from front to rear.
class CircularQueue:
    def __init__(self,capacity):
        self.capacity=capacity
        self.queue=[None]*self.capacity
        self.front=0
        self.rear=0
    
    def enqueue(self,x):
        if self.is_full():
            return False
        self.rear=(self.rear+1)%self.capacity
        self.queue[self.rear]=x
        return True
    
    def dequeue(self):
        if self.is_empty():
            return False
        self.front=(self.front+1)%self.capacity
        removed=self.queue[self.front]
        return removed

    def is_full(self):
        return (self.rear+1)%self.capacity==self.front
        
    def is_empty(self):
        return self.front==self.rear

cq=CircularQueue(5)
print(cq.enqueue(10))
print(cq.enqueue(20))
print(cq.enqueue(30))
print(cq.enqueue(40))
print(cq.dequeue())
print(cq.dequeue())
print(cq.enqueue(50))
print(cq.enqueue(60))
print(cq.enqueue(70))
i=(cq.front+1)%cq.capacity
while True:
    print(cq.queue[i])
    if i==cq.rear:
        break
    i=(i+1)%cq.capacity

#Q3:(Linked List) Write find_middle(head) using the slow and fast pointer technique (for an even length, return the second middle). Test on 1→2→3→4→5 and 1→2→3→4. In a comment, state the time and space complexity and say why only one traversal is needed.
class ListNode:
    def __init__(self,data):
        self.data=data
        self.next=None
    
def find_middle(head):
    slow=head
    fast=head
    while fast!=None and fast.next!=None:
        slow=slow.next
        fast=fast.next.next
    return slow.data

def make_list(values):
    if len(values)==0:
        return None
    
    head=ListNode(values[0])
    current=head
    for v in values[1:]:
        current.next=ListNode(v)
        current=current.next
    return head

head1 = make_list([1, 2, 3, 4, 5])
print(find_middle(head1))   

head2 = make_list([1, 2, 3, 4])
print(find_middle(head2))   

   #Time complexity=O(n) because traversal depend on number of nodes 
   #onely one traversal required because fast traverse double the slow so at the end when fast reach the final node slow is exactly at the middle 
   #space complexity+O(1) because only two pointers are used

#Q4:(Tree) Write height(root) (empty tree is -1, single node is 0) and search(root, key) returning True/False. Build a BST by inserting 1, 2, 3, 4, 5 in this order and print its height. On paper, in a comment: what is the worst-case time of search on a BST with n nodes, and which insertion order causes it?
class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right
    
def height(root):
    if root is None:
        return -1
    elif root.left is None and root.right is None:
        return 0
    left_height=height(root.left)
    right_height=height(root.right)
    return 1+max(left_height,right_height)
    
def search(root,key):
    if root is None:
        return False
    if key == root.data:
        return True
    if key<root.data:
        return search(root.left,key)
    else:
        return search(root.right,key)
    
def insert(root,key):
    if root is None:
        return TreeNode(key)
    if key<root.data:
        root.left=insert(root.left,key)
    else:
        root.right=insert(root.right,key)
    return root

root=None
lst=[1,2,3,4,5]
for x in lst:
    root=insert(root,x)
print(height(root))

    # Worst-case search time: O(n)
    # Caused by sorted insertion order (increasing or decreasing), 
    # which creates a skewed tree (like a linked list)

#Q5:(Tree) A binary tree has preorder traversal A B D E C F and inorder traversal D B E A F C.
#On paper, in a comment: draw the tree, write its postorder traversal, its height (a single node has height 0), and the number of leaf nodes.
#In code: write a recursive build_tree(preorder, inorder) that reconstructs the tree, and a postorder(root) function. Print the postorder traversal from your tree and check that it matches your paper answer.
'''sol:
preorder:A B D E C F  (root->left->right) 
inorder: D B E A F C   (left->right->root)
from preorder we can say that A is root
from inorder D B E is in left branch and F C is in right branch 
in left branch consisting of D B E , from preorder we can say that B is root.left
so root.left.left=D and root.left.right=B 
now for right sub branch consist of C and F 
from preorder C appear first so C is root.right and F is its left child 
so 
root=A
root.left=B
root.right=C
root.left.left=D
root.left.right=E
root.right.left=F

postorder(left->right->root):D E B F C A
height=2
leaf nodes=D E F
'''
class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

def build_tree(preorder,inorder):
    if not preorder or not inorder:
        return None
    root_val=preorder[0]
    root=TreeNode(root_val)
    idx=inorder.index(root_val)
    root.left=build_tree(preorder[1:1+idx],inorder[:idx])
    root.right=build_tree(preorder[1+idx:],inorder[idx+1:])
    return root

def postorder(root):
    if root is None:
        return 
    postorder(root.left)
    postorder(root.right)
    print(root.data, end=" ")

pre = "A B D E C F".split()
ino = "D B E A F C".split()
root = build_tree(pre, ino)
postorder(root)