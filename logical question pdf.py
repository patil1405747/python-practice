#even or odd
num=10
if num % 2==0:
    print("even number")
else:
    print("odd number")

#largest number
a=10
b=20
c=30
if a>b and a<c:
    print("A is largest")
elif( b>c):
    print("B is largest")
else:
    print("C is largest")    

#reverse number
num=12345
rev=0
while num > 0:
    digit=num % 10
    rev=rev * 10 + digit
    num=num//10
    print(rev) 

#prime number
num=7
if num > 1:
    for i in range(2,num):
        if num % i==0:
            print("not prime")
            break
    else:
      print("prime")
else: 
       print("not prime")  

#fact number
num=5
fact=1
for i in range(1,num,+2):
    fact=fact*i
print(fact)                 

#fibancci series
a=0
b=1
for i in range(7):
    print(a)
    a,b=b,a+b

#swap to numbers
a=10
b=20
a,b=b,a
print(a,b)

#negative numbers
num=-5
if num > 0:
    print("positive")
elif num <0:
    print("negative")
else:
    print("zero")        
