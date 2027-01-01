#Q1:Selection sort [64, 25, 12, 22, 11], printing the list after each pass.
def selection_sort(arr):
    for i in range(len(arr)-1):
        min_index=i
        for j in range(i+1,len(arr)):
            if arr[j]<arr[min_index]:
                min_index=j
        temp=arr[j]
        arr[i]=arr[min_index]
        arr[min_index]=temp
    return arr

print(selection_sort([64,25,12,22,11]))

#Q2:Write a recursive fib(n) with a call counter. On paper, first write fib(5) and the number of calls. Then verify.
'''fib(5)=fib(4)+fib(3)
fib(5)=fib(3)+fib(2)+fib(2)+fib(1)
fib(5)=fib(2)+fib(1)+fib(1)+fib(0)+fib(1)+fib(0)+fib(1)
fib(5)=fib(1)+fib(0)+fib(1)+fib(1)fib(0)+fib(1)+fib(0)+fib(1)

number of call=15
'''
count=0
def fib(n):
    global count
    count+=1
    if n==0:
        return 0
    if n==1:
        return 1
    return fib(n-1) + fib(n-2)

n=5
print(fib(n))
print(count)

#Q3:Evaluate the postfix "5 1 2 + 4 * + 3 -" using a stack. Expected output on paper first.
def postfix(exp):
    stack=[]
    for ch in exp.split():
        if ch.isdigit():
            stack.append(ch)
        else:
            a=int(stack.pop())
            b=int(stack.pop())
            if ch=="+":
                stack.append(b+a)
            if ch=="-":
                stack.append(b-a)
            if ch=="*":
                stack.append(b*a)
            if ch=="/":
                stack.append(b/a)
    return stack[0]

print(postfix("5 1 2 + 4 * + 3 -"))
'''
stack=[]
stack=[5] ->append 5
stack=[5 1]  ->append 1
stack=[5 1 2]-> append 2
stack=[5 3] -> append 1+2
stack=[5 3 4] -> append 4
stack=[5 12] -> append 3*4
stack=[17] ->append 5+12
stack=[17 3] -> append 3
stack=[14] -> append 17-3
'''

#Q4:Write insert_sorted(head, value) for a sorted linked list. On 1→3→5 insert 4, then 0, then 9, printing after each.
class ListNode:
    def __init__(self, data, next=None):
        self.data=data
        self.next=next

def insert_sorted(head,value):
    if head is None or value<head.data:
        new_node= ListNode(value)
        new_node.next=head
        return new_node
    
    current=head
    while current.next is not None and current.data<=value:
        current=current.next
    new_node=ListNode(value)
    new_node.next=current.next
    current.next=new_node
    return head

def print_list(head):
    current=head
    while current!=None:
        print(current.data, end=" ")
        current=current.next

n1=ListNode(1)
n2=ListNode(3)
n3=ListNode(5)
n1.next=n2
n2.next=n3
head=n1
head=insert_sorted(head,4)
print_list(head)
print()
head=insert_sorted(head,0)
print_list(head)
print()
head=insert_sorted(head,9)
print_list(head)

'''
Q5:In a comment: best, average and worst-case time of insertion sort, and the input that gives the best case and the one that gives the worst.
# Best case: O(n) — already sorted (ascending) input
# Average case: O(n^2) — random order input
# Worst case: O(n^2) — reverse sorted (descending) input
'''





