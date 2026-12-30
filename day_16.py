#Q1:Write char_count(s) returning a dictionary of character frequencies. Print it for "banana".
def char_count(s):
    dic={}
    for ch in s:
        if ch not in dic:
            dic[ch]=1
        else:
            dic[ch]+=1
    return dic 

print(char_count("banana"))

#Q2:Write is_balanced(expr) for round brackets only, using a stack. Test "(()())" and "(()".

def is_balanced(expr):
    stack=[]
    for ch in expr:
        if ch=="(":
            stack.append(ch)
        elif ch==")":
            if not stack:
                return False
            else:
                stack.pop()
    if len(stack)==0:
        return True
    else:
        return False

print(is_balanced("(()())"))
print(is_balanced("(()"))

#Q3:Bubble sort [5, 1, 4, 2, 8] while counting swaps. Print the sorted list and the swap count.
def bubble_sort(s):
    n=len(s)
    count=0
    for i in range(n-1):
        for j in range(n-1-i):
            if s[j]>s[j+1]:
                temp=s[j]
                s[j]=s[j+1]
                s[j+1]=temp
                count+=1
    print(s)
    print(count)
bubble_sort([5,1,4,2,8])

#Q4:Write a recursive sum_digits(n). Print it for 2345.
def sum_digits(n):
    if n==0:
        return 0
    return (n%10) + sum_digits(n//10)

print(sum_digits(2345))

'''
Q5:Time complexity of for i in range(n): for j in range(0, n, 2): print(i, j), with the reason.
for i in range(n):
    for j in range(0,n,2):
        print(i,j)

sol:for each value of i,j=0,2,4,6,8,....n let j runs for k interations i.e, j runs for k=n/2 times
so work of j =O(n/2) 
now i itself run for n times so 
T(n)=O(n*n/2)=O(n^2) neglecting the constant term
'''
