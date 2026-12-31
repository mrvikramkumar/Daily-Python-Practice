#Q1:Hash table of size 7, h(k) = k mod 7, linear probing. On paper, insert 50, 700, 76, 85, 92 and write the final table. Then verify with code.
'''sol:
h(50)=50%7=1 so the so 50 occupied the index 1
h(700)=700%7=0 so the so 700 occupied the index 0
h(76)=76%7=6 so the so 76 occupied the index 6
h(85)=85%7=1 now index 1 is already occupied so 85 move to index 2 which is empty so 85 occupied index2
h(92)=92%7=1 again index 1 is already occupied so it move to index 2 which is already occupied so it again move to index 3 which is empty so it occupied index 3

index -> key 
0->700
1->50
2->85
3->92
4-> Empty
5-> Empty
6-> 76
'''
class HashTable:
    def __init__(self,size):
        self.size=size
        self.table=[None for _ in range(self.size)]

    def hash_function(self,key):
        return key%self.size

    def insert(self,key):
        index=self.hash_function(key)
        i=0
        while i<len(self.table):
            new_index=(index+i)%self.size
            if self.table[new_index] is None:
                self.table[new_index]=(key)
                break
            else:
                i+=1

h=HashTable(7)
h.insert(50)
h.insert(700)
h.insert(76)
h.insert(85)
h.insert(92)
print(h.table)

#Q2:Implement a queue using two stacks as a class with enqueue and dequeue. Do: enqueue 1, 2, dequeue, enqueue 3, dequeue, dequeue. Print the three dequeued values.
class Queue:
    def __init__(self):
        self.queue=[]

    def enqueue(self,x):
        self.queue.append(x)

    def dequeue(self):
        return self.queue.pop(0)

q=Queue()
q.enqueue(1)
q.enqueue(2)
print(q.dequeue())
q.enqueue(3)
print(q.dequeue())
print(q.dequeue())

#Q3:Write delete_value(head, x) that works for the head, a middle node and a missing value. On 1→2→3→4 delete 1, then 3, then 99, printing the list after each.
class ListNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

def delete_value(head,x):
    if head is None:
        return None
    if head.data==x:
        return head.next
    current=head
    while current is not None and current.next is not None:
        if current.next.data==x:
            current.next=current.next.next
        current=current.next

    return head

def print_list(head):
    current=head
    while current!=None:
        print(current.data, end=' ')
        current=current.next 

n1=ListNode(1)
n2=ListNode(2)
n3=ListNode(3)
n4=ListNode(4)
n1.next=n2
n2.next=n3
n3.next=n4
head=n1
head=delete_value(head,1)
print_list(head)
print(' ')
head=delete_value(head,3)
print_list(head)
print(' ')
head=delete_value(head,99)
print_list(head)

#Q4:Using your insert function, insert 10, 5, 15, 3, 7 into a BST. Print the inorder traversal and the height (a single node has height 0).
class TreeNode:
    def __init__(self,data,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

def insert(root,x):
    if root is None:
        return TreeNode(x)
    if x<root.data:
        root.left=insert(root.left,x)
    else:
        root.right=insert(root.right,x)
    return root

def inorder(root):
    if root is None:
        return None
    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)

def height(root):
    if root is None:
        return -1
    left_size=height(root.left)
    right_size=height(root.right)

    return 1+max(left_size,right_size)

root=None
for x in [10,5,15,3,7]:
    root=insert(root,x)

inorder(root)
print()
print(height(root))

#Q5:Write an iterative binary_search(lst, target) returning the index or -1. Test on [2, 4, 6, 8, 10, 12] for 10 and 5.
def binary_search(lst,target):
    n=len(lst)
    low=0
    high=n-1

    while low<=high:
        mid=(low+high)//2
        if lst[mid]==target:
            return mid
        elif target<lst[mid]:
            high=mid-1
        else:
            low=mid+1
    return -1

print(binary_search([2,4,6,8,10,12],10))
print(binary_search([2,4,6,8,10,12],5))