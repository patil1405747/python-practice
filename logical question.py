#prime number
num=7
for i in range(2,num):
    if num  % i==0:
        print("not prime")
        break
else:
    print("prime")

#largest three number
a=int(input("enter first number:"))
b=int(input("enter second number:"))
c=int(input("enter third number:"))
if a>=b and a>=c:
    print("largest:",a)
elif b>=a and b>=c:
    print("largest:",b)
else:
    print("largest:",c)  

#palindrome number
num=int(input("enter number:"))
temp=num
rev=0
while num>0:
    digit=num%10
    rev=rev * 10 +digit
    num=num//10
if temp==rev:
    print("palindrome")
else:
    print("not palindrome")

#armstrong number
num=int(input("enter number:"))
temp=num
power=len(str(num))
total=0
while num>0:
    digit=num%10
    total = total+digit**power
    num=num//10
if temp ==total:
    print("armstrong number")
else:
    print("not armstrong")

#fibonacci series
a=0
b=1
for i in range(num):
    print(a,end=" ")
    a,b=b,a+b    

#find largest element without max()
a=[50,45,20,80,13]
largest=a[0]
for i in a:
    if i > largest:
        largest=i
print("largest:",largest)  

#find second largest without sort
a=[10,20,30,40,50]
largest=second=float('-inf')
for i in a:
    if i > largest:
        second=largest
        largest=i
    elif i>second and i !=largest:
        second=i
print("second largest:",second)           

#remove duplicate elements without set()
a=[10,20,30,40,30,20]
new=[]
for i in a:
    if i not in new:
        new.append(i)
print(new)                              

#separate even and odd numbers
a=[1,2,3,4,5,6,7]
even=[]
odd=[]
for i in a:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("even:",even)
print("odd:",odd)  

#find missing number
a=[1,2,3,4,5,6]
n=6
total=n*(n+1)//2
missing=total-sum(a)
print("missing number:",missing)

#find largest and smallest in tuple
t=(45,12,89,23,6,67)
largest=t[0]
smallest=t[0]
for i in t:
    if i > largest:
        largest=i
    if i < smallest:
        smallest=i
print("largest:",largest)
print("smallest:",smallest) 

#count element occurrences
t=(10,20,10,30,10,40)
count=0
for i in t:
    if i==10:
        count=count+1
print(count)

#find coman elements using sets 
list1=[10,20,30,40]
list2=[30,40,50,60]
a=set(list1)
b=set(list2)
print(a& b)