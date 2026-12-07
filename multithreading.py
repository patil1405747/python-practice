import threading
import time
class demo:
    def m1(self):
        for i in range(6):
            print("m1:",i)
            time.sleep(1)
    def m2(self):
        for i in range(6):
            print("m2:",i)
            time.sleep(i)
d=demo()
t1=threading.Thread(target=d.m1)
t2=threading.Thread(target=d.m2)
t1.start()
t2.start()



def task1():
    for i in  range(1,6):
        print("thread 1:",i)
def task2():
    for i in range(1,6):
        print("thread 2:",i)
t1=threading.Thread(target=task1)
t2=threading.Thread(target=t2)
t1.start()
t2.start()
t1.join()
t2.join()
print("main thread completed")



def morning():
    for i in range(5):
        print("good morning")
def evening():
    for i in range(5):
        print("good evening")
t1 = threading.Thread(target=morning)
t2 = threading.Thread(target=evening)
t1.start()
t2.start()
t1.join()
t2.join()
print("main thread finished") 
 

import threading
def student():
 print("student name:,rahul")
 print("age:22")

 def marks():
     print("student marks:85")
     print("student age: 80")
d1=threading.Thread(target=student)
d2=threading.Thread(target=student)
d1.start()
d2.start()    


                                    
