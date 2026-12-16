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
        if fast==None:
            return slow.next.data 
        else:
            return slow.data 
  
   #Time complexity=O(n) because traversal depend on number of nodes 
   #onely one traversal required because fast and slow follow the same path
   #space complexity+O(1) because only two pointers are used

#Q4:(Tree) Write height(root) (empty tree is -1, single node is 0) and search(root, key) returning True/False. Build a BST by inserting 1, 2, 3, 4, 5 in this order and print its height. On paper, in a comment: what is the worst-case time of search on a BST with n nodes, and which insertion order causes it?
class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right
    
    def height(self,root):
        if root is None:
            return -1
        elif root.left is None and root.right is None:
            return 0
        left_height=self.height(root.left)
        right_height=self.height(root.right)
        return 1+max(left_height,right_height)
    
    def search(self,root,key):
        if root is None:
            return False
        if key == root.data:
            return True
        if key<root.data:
            return self.search(root.left,key)
        else:
            return self.search(root.right,key)
    
    def insert(self,root,key):
        if root is None:
            return TreeNode(key)
        if key<root.data:
            root.left=self.insert(root.left,key)
        else:
            root.right=self.insert(root.right,key)
        return root

root=None
lst=[1,2,3,4,5]
for x in lst:
    root=insert(root,x)
print(height(root))

    #worst case search time=O(n)

#Q5:(Tree) A binary tree has preorder traversal A B D E C F and inorder traversal D B E A F C.
#On paper, in a comment: draw the tree, write its postorder traversal, its height (a single node has height 0), and the number of leaf nodes.
#In code: write a recursive build_tree(preorder, inorder) that reconstructs the tree, and a postorder(root) function. Print the postorder traversal from your tree and check that it matches your paper answer.
