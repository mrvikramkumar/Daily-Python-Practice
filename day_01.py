# Q1:Write a function second_most_frequent(lst) that returns the element with the second-highest frequency (no Counter, no sorted()).
def second_most_frequent(lst):
    dic={}
    for x in lst:
        if x not in dic:
            dic[x]=1
        else:
            dic[x]+=1
    lst1=[]
    for x in dic:
        if dic[x] not in lst1:
            lst1.append(dic[x])
    lst2=[]
    while lst1!=[]:
        largest=lst1[0]
        for x in lst1:
            if x>largest:
                largest=x
        lst2.append(largest)
        lst1.remove(largest)
    
    if len(lst2)>=2:
        for x in dic:
            if dic[x]==lst2[1]:
                return x 

print(second_most_frequent([1,2,1,3,1,2]))

#Q2:Using recursion, write array_all_positive_recursive(lst, index=0) that returns True if all elements are positive, else False (no loops, no all()).
def array_all_positive_recursive(lst,index=0):
    if index>=len(lst):
        return True
    
    if lst[index]>0:
        return array_all_positive_recursive(lst,index+1)
    else:
        return False

#Q3: Create a class Matrix with attribute data (2D list). Add a method transpose() that returns a new transposed matrix, and a class method from_flat(cls, flat_list, rows, cols) that builds a matrix from a flat list (e.g. from_flat([1,2,3,4,5,6], 2, 3) gives [[1,2,3],[4,5,6]]).
class Matrix:
    def __init__(self,data):
        self.data=data
        
    def transpose(self):
        rows = len(self.data)
        cols = len(self.data[0])
        new_data = []
        for c in range(cols):
            new_row = []
            for r in range(rows):
                new_row.append(self.data[r][c])
            new_data.append(new_row)
        return Matrix(new_data)

    @classmethod
    def from_flat(cls,flat_list,rows,cols):
        result=[]
        for r in range(rows):
            start=r*cols
            end=start+cols
            result.append(flat_list[start:end])
        return cls(result)
m = Matrix.from_flat([1, 2, 3, 4, 5, 6], 2, 3)
print("Original:", m.data)

t = m.transpose()
print("Transposed:", t.data)

'''
Q4:What is the time complexity of this code, and why?
i = 1
while i < n:
    j = i
    while j > 0:
        j = j - 1
        print(i, j)
    i = i * 2
'''
'''
sol.:
for outer loop the value of i will be 1,2,4,8,.......,n
inner loop run for 1 times for i=1, 2 times for i=2 , 4 times for i=4 and so on for n times for n=n
so the loop run for total 1+2+4+8+....+n
so time complexity=O(1+2+4+8+....+n)=O(2n-1)=O(n) as 1,2  is constant term 
'''

#Q5:Using recursion, write remove_consecutive_duplicates(s) that removes consecutive duplicate characters (e.g. "aaabbbcc" gives "abc").
def remove_consecutive_duplicates(s):
    if len(s)<=1:
        return s
    
    if s[0]==s[1]:
        return remove_consecutive_duplicates(s[1:])
    else:
        return s[0] + remove_consecutive_duplicates(s[1:])

