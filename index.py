# 1. Write a python script to multiple 2 or 3 or 4 numbers with a single multiply method in a class using method overloading.
class Calculator:
    def multiply(self, *args):
        result = 1
        for x in args:
            result *= x
        return result

c = Calculator()
print(c.multiply(2, 3))
print(c.multiply(2, 3, 4))
print(c.multiply(2, 3, 4, 5))

# 2. Write a python script to create a user account class with 2 instance variables (userid and balance). Create 3 user objects and add all the users using operator overloading.
class UserAccount:
    def __init__(self, userid, balance):
        self.userid = userid
        self.balance = balance

    def __add__(self, other):
        return UserAccount("TOTAL", self.balance + other.balance)

u1 = UserAccount(1, 1000)
u2 = UserAccount(2, 2000)
u3 = UserAccount(3, 3000)

total = u1 + u2 + u3

# 3. Write a python script to create a to print the above user account object using operator overloading (hint __str__ method).
class UserAccount:
    def __init__(self, userid, balance):
        self.userid = userid
        self.balance = balance

    def __str__(self):
        return f"UserID: {self.userid}, Balance: {self.balance}"

    def __add__(self, other):
        return UserAccount("TOTAL", self.balance + other.balance)

print(total)

# 4. Write a python script to create two Threads. First thread will print all Even numbers and Second thread will print all Odd numbers till 100.
from threading import Thread

def print_even():
    for i in range(0, 101, 2):
        print("Even:", i)

def print_odd():
    for i in range(1, 100, 2):
        print("Odd:", i)

t1 = Thread(target=print_even)
t2 = Thread(target=print_odd)

t1.start()
t2.start()

# 5. Write a python script to create 2 threads to add all the values from 1 to 100.
from threading import Thread

def add_numbers():
    total = sum(range(1, 101))
    print("Sum:", total)

t1 = Thread(target=add_numbers)
t2 = Thread(target=add_numbers)

t1.start()
t2.start()

# 6. Write a python script to create 5 threads to fill a list with random numbers till 100.
from threading import Thread
import random

numbers = []

def fill_list():
    for _ in range(20):
        numbers.append(random.randint(1, 100))

threads = []
for _ in range(5):
    t = Thread(target=fill_list)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(numbers)

# 7. Write a python script to create a clock where 1st thread will print the current time every second and 2nd will print “1 Minute Completed” after every 1 minute.
from threading import Thread
import time

def show_time():
    while True:
        print(time.ctime())
        time.sleep(1)

def minute_message():
    while True:
        time.sleep(60)
        print("1 Minute Completed")

Thread(target=show_time).start()
Thread(target=minute_message).start()

# 8. Write a python script to change the name of the Thread.
from threading import Thread

def task():
    print("Thread running")

t = Thread(target=task, name="MyThread")
print(t.name)
t.start()

# 9. Write a python script to join 2 threads after printing completing the first Question.
from threading import Thread

def job():
    print("Job done")

t1 = Thread(target=job)
t2 = Thread(target=job)

t1.start()
t2.start()

t1.join()
t2.join()

print("Both threads finished")

# 10. Write a python script to check whether a given number is prime or armstrong number using 2 different threads.
from threading import Thread

def check_prime(n):
    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            return
    print("Prime Number")

def check_armstrong(n):
    s = sum(int(d)**3 for d in str(n))
    if s == n:
        print("Armstrong Number")
    else:
        print("Not Armstrong")

num = 153

Thread(target=check_prime, args=(num,)).start()
Thread(target=check_armstrong, args=(num,)).start()

# COMPLETE ASSIGNMENT 26
