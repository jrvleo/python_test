#it is a basic python file
''' python file every time ends with the extension of .py
and python is dynamically typed language'''

'''
import sys
name,no  = input("Enter your name : "),int(input("Enter your roll no : "))
name,no  = no,name
print(f"Hello {name} and your number is {no}")
name_len = sys.getsizeof(name)
print(name_len)

# if condition
n = int(input("enter a number : " ))
print("the entered no is even") if(n % 2 == 0) else print("the entered no is odd")

#operators arithmetic
a=10
b=2
print(f"{a}/{b} = {a/b}")
print(f"{a}//{b} = {a//b}")
print(f"{a}*{b} = {a*b}")
print(f"{a}-{b} = {a-b}")
print(f"{a}+{b} = {a+b}")
print(f"{a}**{b} = {a**b}")
print(f"{a}%{b} = {a%b}")

#operators assignment
#n = int(input("enter number : "))
sum=0
num = [1,2,3,4,5,6,7,8,9,0]

for i in num:
    sum += i;
print("sum of ",num," is {}".format(sum))

num= [1,2,3,4,5,6,7,8,9,8,7,6,5,4,3,2,1]
max_num = num[1]
for i in num:
    if (num[i] > num[i+1]):
        max_num = num[i]
print(max_num)        


while True:
 age = int (input("enter your age : "))
 if age >= 18 and age <= 25:
    print ("time to marry")
 else : print("fuck")

 no = 12
 what = isinstance(no,str) #or type(no) == int
 print(what)

  result=34
 if result is not 34 : print("result is positive")

  bl=['raghu','sreenu','sai']
 user=input("enter user name : ")
 print("normal") if user not in bl else print("fuck")


  listr = [9,8,7]
 print(listr[1],listr[2],sep="-")


 for i in range(1,10,2): print("hello")

  #list methods
 n = int(input("how many list values you want:"))
 
 lis = []
 for i in range (0,n):
     value=int(input(f"enter value {i} : "))
     lis.append(value)
     
 print("before list",lis)
 lis.append(4)
 print("after 4 append",lis)
 lis.insert(0,0)
 print("after adding 0 at starting ", lis)
 lis.remove(3)
 print("after removing 3 from list",lis)
 lis.pop()
 print("after applying pop normal",lis)
 lis.pop(-2)
 print("after applying pop index ",lis)

 lis.sort()
 print("after sorting ascending",lis)
 lis.sort(reverse=True)
 print("after sorting descending",lis)
 lis.reverse()
 print("after reversing lis",lis)

 print("The length of the list is : ",len(lis))
 print("3 occurances in list",lis.count(3))
 print("value at index 4 is : ",lis.index(4))
 lis.clear()
 print(lis)


  #tuple
  ntup = (2,3,4,2)
 #we only read data from tuple data type we cannot overwrite it directly
 print("tuple elements is : ",ntup)
 print("tuple has elements count: ",ntup.count(2))
 print("tuple value at index 3 is :",ntup.index(2))
 print("tuple length : ",len(ntup))

 #set
  setn = {2,3,4,5,2,32,1}
 print("befor operations set ",setn)
 setn.add(6)
 print("after adding 6 ",setn)
 setn.remove(2)
 print("after removing 2 ", setn)
 setn.discard(50)
 print("after discarding 50 from set",setn)
 print(len(setn))
 setn.pop()
 print(setn)

 a = {1,2,3}
 b = {2,3,4}

 u=a.union(b)          # {1,2,3,4}
 i=a.intersection(b)   # {2,3}
 d=a.difference(b)     # {1}
 sd=a.symmetric_difference(b)
 print(u,i,d,sd)



'''

while True:

 lis=[1,2,3,4,5,3,3,2,1]
 unique=list(set(lis))
 print(unique)
 

 
 

 
 again = input("Run again?(y/n): ").lower()
 if again not in ['y','yes']:
     break

