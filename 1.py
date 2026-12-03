n=12345
num=str(n)
print(num[::-1])

num=12345
rev=0
for i in range(len(str(num))):
    digit=num%10
    rev=rev*10+digit
    num=num//10
print(rev)